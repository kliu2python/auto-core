import json
import uuid
import asyncio
import shutil
import base64
import os
import secrets
import traceback
import logging
import subprocess
from datetime import datetime
from typing import Optional, List, Dict, Any
from pathlib import Path
from pydantic import BaseModel, Field
from fastapi import APIRouter, WebSocket, Body, WebSocketDisconnect, Depends, HTTPException, status, BackgroundTasks, File, UploadFile, Form, Request
from fastapi.responses import FileResponse, Response
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import jwt
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.engine.agent import StreamingSupervisor
from app.engine.agent.planner import Planner
from app.engine.worker import execute_automation_task
from app.engine.docker_executor import DockerManager
from app.engine.soar.registry import registry
from app.core.config import SCRIPTS_DIR, KNOWLEDGE_DIR, REPORTS_DIR, SECRET_KEY, ALGORITHM, redis_client
from app.core.auth import verify_password, get_password_hash, create_access_token, get_user
from app.core.database import get_db, User, Group, Task, Credential, Issue, IssueReply, Attachment, ScriptRun, MetaTestCase, ComposedTestCase, ConfigMap, TestCaseHistory, TestCaseRun, TaskExecutionState, BatchTestTarget
from app.engine.reliability import execution_state_to_summary

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token", auto_error=False)
logger = logging.getLogger(__name__)

def _task_detail_payload(task: Task, execution_state: Optional[TaskExecutionState] = None, include_private: bool = True) -> Dict[str, Any]:
    payload = {
        "id": task.id,
        "url": task.url,
        "mission": task.mission,
        "goal": task.goal,
        "status": task.status,
        "plan": json.loads(task.plan) if task.plan else None,
        "is_public": task.is_public,
        "enable_uiux": task.enable_uiux,
        "generation_mode": task.generation_mode,
        "failure_reason": task.failure_reason,
        "group_id": task.group_id,
        "group": task.group.name if task.group else "Global",
        "started_at": task.started_at.isoformat() if task.started_at else None,
        "finished_at": task.finished_at.isoformat() if task.finished_at else None,
        "video_url": _task_video_url(task.id) or task.video_url,
        "execution_state": execution_state_to_summary(execution_state),
        "share_token": task.share_token if include_private else None,
    }
    if include_private:
        payload.update({
            "credential_id": task.credential_id,
            "credential": {"name": task.credential.name} if task.credential else None,
            "config_map_id": task.config_map_id,
            "config_map": {"name": task.config_map.name} if task.config_map else None,
        })
    else:
        payload.update({
            "credential_id": None,
            "credential": None,
            "config_map_id": None,
            "config_map": None,
        })
    return payload

def _extract_json_payload(text: str) -> Dict[str, Any]:
    text = text.strip()
    for marker in ("{", "["):
        idx = text.find(marker)
        if idx >= 0:
            return json.loads(text[idx:])
    raise ValueError("agent-mobile returned no JSON payload")

def _run_agent_mobile_json(*args: str, timeout_s: int = 30) -> Dict[str, Any]:
    cmd = ["agent-mobile", *args, "--json"]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout_s)
    except FileNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="agent-mobile CLI is not installed in the server container.",
        ) from exc
    except subprocess.TimeoutExpired as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"agent-mobile {' '.join(args)} timed out.",
        ) from exc

    output = result.stdout or result.stderr
    if result.returncode != 0:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"agent-mobile {' '.join(args)} failed: {output.strip()}",
        )
    try:
        payload = _extract_json_payload(output)
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"agent-mobile {' '.join(args)} returned invalid JSON: {output.strip()}",
        ) from exc
    return payload if isinstance(payload, dict) else {"items": payload}

def _normalize_agent_mobile_device(device: Dict[str, Any]) -> Dict[str, Any]:
    provider_device_id = device.get("provider_device_id") or device.get("udid") or str(device.get("id", ""))
    raw_info = ((device.get("raw_payload") or {}).get("raw_payload") or {}).get("info") or {}
    is_available = bool(device.get("is_available"))
    return {
        "id": provider_device_id,
        "name": device.get("name") or provider_device_id,
        "platform": str(device.get("platform") or "unknown").lower(),
        "version": device.get("version") or device.get("os_version") or raw_info.get("os_version") or "unknown",
        "status": "available" if is_available else "busy",
        "udid": device.get("udid") or provider_device_id,
        "provider": device.get("provider") or "",
        "pool": device.get("pool_id") or "",
        "owner": device.get("owner_id") or "",
        "appium_url": device.get("appium_url") or device.get("server_url") or raw_info.get("appium_url") or raw_info.get("server_url"),
        "agent_mobile": {
            "id": device.get("id"),
            "is_available": is_available,
            "has_appium_session": bool(device.get("has_appium_session")),
            "is_appium_up": bool(device.get("is_appium_up")),
            "lease_expires_at": device.get("lease_expires_at"),
            "session_worker_id": device.get("session_worker_id"),
            "session_id": device.get("session_id"),
            "last_seen_at": device.get("last_seen_at"),
        },
    }

def _agent_mobile_devices() -> List[Dict[str, Any]]:
    payload = _run_agent_mobile_json("devices")
    return [_normalize_agent_mobile_device(d) for d in payload.get("devices", [])]

def _find_agent_mobile_device(device_id: str) -> Optional[Dict[str, Any]]:
    for device in _agent_mobile_devices():
        raw = device.get("agent_mobile", {})
        candidates = {
            str(device.get("id", "")),
            str(device.get("udid", "")),
            str(raw.get("id", "")),
            str(raw.get("provider_device_id", "")),
            str(raw.get("udid", "")),
        }
        if device_id in candidates:
            return device
    return None

async def _ensure_mobile_resource_available(device_id: str) -> Optional[Dict[str, Any]]:
    device = await asyncio.to_thread(_find_agent_mobile_device, device_id)
    if not device:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "message": f"agent-mobile devices did not return mobile resource {device_id}.",
                "resource_id": device_id,
                "source": "agent-mobile devices",
            },
        )
    if device.get("status") != "available":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "message": f"agent-mobile devices reports {device_id} is {device.get('status', 'unavailable')}.",
                "resource_id": device_id,
                "source": "agent-mobile devices",
                "device": device,
            },
        )
    return device

# --- Auth Dependencies ---
async def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    if not token: raise HTTPException(status_code=401, detail="Not authenticated")
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        u = get_user(db, payload.get("sub"))
        if not u: raise HTTPException(status_code=401, detail="User not found")
        return u
    except: raise HTTPException(status_code=401, detail="Invalid token")

async def get_current_user_optional(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> Optional[User]:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return get_user(db, payload.get("sub"))
    except:
        return None

def check_admin(user: User):
    if user.role != "admin": raise HTTPException(status_code=403)

# --- Issue Collection (Community) ---
@router.get("/issues")
async def list_issues(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    issues = db.query(Issue).order_by(Issue.created_at.desc()).all()
    return [{
        "id": i.id,
        "title": i.title,
        "content": i.content,
        "status": i.status,
        "type": i.issue_type,
        "priority": i.priority,
        "fix_schedule": i.fix_schedule,
        "created_at": i.created_at.isoformat(),
        "finished_at": i.finished_at.isoformat() if i.finished_at else None,
        "creator": i.creator.username,
        "attachments": [{
            "id": a.id,
            "filename": a.filename,
            "content_type": a.content_type
        } for a in i.attachments],
        "replies": [{
            "id": r.id,
            "user": r.user.username,
            "content": r.content,
            "created_at": r.created_at.isoformat()
        } for r in i.replies]
    } for i in issues]

@router.post("/issues")
async def create_issue(
    title: str = Form(...), 
    content: str = Form(...), 
    issue_type: str = Form("bug"), 
    priority: str = Form("medium"), 
    files: List[UploadFile] = File(None),
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
):
    new_issue = Issue(title=title, content=content, issue_type=issue_type, priority=priority, creator_id=current_user.id)
    db.add(new_issue)
    db.flush() # Get issue ID
    
    if files:
        for file in files:
            if not file.filename: continue
            content = await file.read()
            attachment = Attachment(
                issue_id=new_issue.id,
                filename=file.filename,
                content_type=file.content_type,
                data=content
            )
            db.add(attachment)
            
    db.commit()
    return {"status": "success"}

@router.get("/attachments/{attachment_id}")
async def get_attachment(attachment_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    attachment = db.query(Attachment).get(attachment_id)
    if not attachment: raise HTTPException(status_code=404)
    
    return Response(
        content=attachment.data,
        media_type=attachment.content_type,
        headers={"Content-Disposition": f"inline; filename={attachment.filename}"}
    )

@router.put("/issues/{issue_id}/admin_update")
async def admin_update_issue(issue_id: int, status: Optional[str] = Body(None), priority: Optional[str] = Body(None), schedule: Optional[str] = Body(None), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin(current_user)
    issue = db.query(Issue).get(issue_id)
    if not issue: raise HTTPException(status_code=404)
    
    if status: 
        issue.status = status
        if status == "completed" and not issue.finished_at:
            issue.finished_at = datetime.utcnow()
        elif status != "completed":
            issue.finished_at = None
            
    if priority: issue.priority = priority
    if schedule is not None: issue.fix_schedule = schedule
    
    db.commit()
    return {"status": "success"}

@router.post("/issues/{issue_id}/reply")
async def reply_to_issue(issue_id: int, content: str = Body(..., embed=True), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    issue = db.query(Issue).get(issue_id)
    if not issue: raise HTTPException(status_code=404)
    new_reply = IssueReply(issue_id=issue_id, user_id=current_user.id, content=content)
    db.add(new_reply); db.commit(); return {"status": "success"}

@router.get("/mobile/available-devices")
async def list_available_mobile_devices():
    return await asyncio.to_thread(_agent_mobile_devices)

@router.delete("/issues/{issue_id}")
async def delete_issue(issue_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    issue = db.query(Issue).get(issue_id)
    if not issue: raise HTTPException(status_code=404)
    if issue.creator_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403)
    db.delete(issue); db.commit(); return {"status": "success"}

# --- Auth & Groups ---
@router.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == form_data.username).first()
    if not user:
        raise HTTPException(status_code=400, detail="User not found")
    if not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect password")
    return {"access_token": create_access_token(data={"sub": user.username, "role": user.role}), "token_type": "bearer", "role": user.role}

@router.get("/groups/list")
async def list_groups(db: Session = Depends(get_db), current_user: Optional[User] = Depends(get_current_user_optional)):
    # Users should only see groups they belong to, admins see all except Global
    # If not logged in (registration), show all groups except Global
    if not current_user or current_user.role == "admin":
        return [{"id": g.id, "name": g.name} for g in db.query(Group).filter(Group.name != "Global").all()]
    else:
        return [{"id": g.id, "name": g.name} for g in current_user.groups if g.name != "Global"]

@router.post("/register")
def register(u: str = Body(...), p: str = Body(...), g_ids: list = Body([]), db: Session = Depends(get_db)):
    # Check if username already exists
    if db.query(User).filter(User.username == u).first():
        raise HTTPException(status_code=400, detail="Username already taken")
    
    hashed = get_password_hash(p)
    role = "admin" if db.query(User).count() == 0 else "user"
    new_user = User(username=u, hashed_password=hashed, role=role)
    if g_ids: new_user.groups = db.query(Group).filter(Group.id.in_(g_ids)).all()
    db.add(new_user); db.commit()
    return {"status": "success"}

from fastapi import APIRouter, Depends, HTTPException, status, Body, WebSocket, WebSocketDisconnect, File, UploadFile, Form

@router.post("/tasks")
async def create_task(
    url: str = Form(...),
    goal: str = Form(...),
    mission: str = Form(""),
    group_id: int = Form(...),
    platform: str = Form("web"),
    platform_config: Optional[str] = Form(None),
    credential_id: Optional[str] = Form(None),
    config_map_id: Optional[str] = Form(None),
    is_public: bool = Form(False),
    generation_mode: str = Form("fuzzy"),
    enable_uiux: bool = Form(True),
    app_file: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Authorization Check
    user_group_ids = [g.id for g in current_user.groups]
    if current_user.role != "admin" and group_id not in user_group_ids:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to create a mission in this group."
        )

    # Process optional integer IDs from Form strings
    final_credential_id = None
    if credential_id and credential_id.lower() != "null":
        try: final_credential_id = int(credential_id)
        except: pass

    final_config_map_id = None
    if config_map_id and config_map_id.lower() != "null":
        try: final_config_map_id = int(config_map_id)
        except: pass

    # Enforce 60 char limit on mission
    if mission:
        mission = mission[:60]
    # 1. Immediately create PENDING record
    task_id = f"task_{uuid.uuid4().hex[:8]}"
    report_dir = REPORTS_DIR / task_id
    report_dir.mkdir(parents=True, exist_ok=True)

    # Handle file upload if present
    final_platform_config = platform_config
    if app_file and platform != "web":
        file_ext = Path(app_file.filename).suffix
        file_name = f"app{file_ext}"
        save_path = report_dir / file_name
        container_app_path = f"/app/reports/{task_id}/{file_name}"
        
        with open(save_path, "wb") as buffer:
            shutil.copyfileobj(app_file.file, buffer)
        
        # Update platform_config with the CONTAINER file path
        if platform_config:
            try:
                config_data = json.loads(platform_config)
                config_data["local_app_path"] = container_app_path
                if "capabilities" in config_data:
                    config_data["capabilities"]["appium:app"] = container_app_path
                final_platform_config = json.dumps(config_data)
            except: pass

    # Check live mobile availability. Do not lock during planning; the worker
    # only needs exclusive access once execution starts.
    if platform != "web" and final_platform_config:
        try:
            config_data = json.loads(final_platform_config)
            device_id = config_data.get("device_id")
            if device_id:
                await _ensure_mobile_resource_available(device_id)
        except HTTPException: raise
        except Exception as e:
            logger.error(f"Failed to check mobile resource availability: {e}")

    # 2. Create Task record
    new_task = Task(
        id=task_id, 
        mission=mission,
        url=url, 
        goal=goal, 
        group_id=group_id, 
        platform=platform,
        platform_config=final_platform_config,
        credential_id=final_credential_id,
        config_map_id=final_config_map_id,
        creator_id=current_user.id,
        status="planning",
        is_public=is_public,
        enable_uiux=enable_uiux,
        generation_mode=generation_mode
    )
    db.add(new_task); db.commit()

    # 3. Asynchronously send to MQ for AI plan generation
    from app.engine.worker import generate_planning_task
    generate_planning_task.delay(url, goal, task_id, generation_mode, final_config_map_id)

    return {"status": "planning_dispatched", "task_id": task_id}

@router.get("/projects")
async def list_projects(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role == "admin":
        groups = db.query(Group).all()
    else:
        groups = current_user.groups
    return [{"id": g.id, "name": g.name} for g in groups]

@router.get("/tasks")
async def list_tasks(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Strictly return AI Mission tasks (missions do not have a case_id in the new world)
    query = db.query(Task).filter(Task.case_id == None)

    if current_user.role == "admin":
        tasks = query.all()
    else:
        group_ids = [g.id for g in current_user.groups]
        tasks = query.filter(
            or_(
                Task.creator_id == current_user.id,
                (Task.is_public == True) & (Task.group_id.in_(group_ids))
            )
        ).all()

    state_by_task = {
        s.task_id: s
        for s in db.query(TaskExecutionState).filter(TaskExecutionState.task_id.in_([t.id for t in tasks])).all()
    } if tasks else {}

    return [{
        "id": t.id,
        "mission": t.mission,
        "goal": t.goal,
        "status": t.status,
        "creator": t.creator.username if t.creator else "System",
        "group": t.group.name if t.group else "Global",
        "is_mine": t.creator_id == current_user.id,
        "created_at": t.created_at.isoformat(),
        "started_at": t.started_at.isoformat() if t.started_at else None,
        "finished_at": t.finished_at.isoformat() if t.finished_at else None,
        "video_url": _task_video_url(t.id) or t.video_url,
        "report_url": t.report_url,
        "is_public": t.is_public,
        "failure_reason": t.failure_reason,
        "execution_state": execution_state_to_summary(state_by_task.get(t.id))
    } for t in tasks]
@router.get("/tasks/{task_id}")
async def get_task_detail(task_id: str, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task: raise HTTPException(status_code=404)
    execution_state = db.query(TaskExecutionState).filter(TaskExecutionState.task_id == task_id).first()
    return _task_detail_payload(task, execution_state, include_private=True)

@router.put("/tasks/{task_id}/share")
async def share_task(task_id: str, is_public: bool = Body(..., embed=True), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task: raise HTTPException(status_code=404)
    if task.creator_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to share this mission")
    
    task.is_public = is_public
    db.commit()
    return {"status": "success", "is_public": task.is_public}

def _build_share_url(request: Request, token: str) -> str:
    return str(request.base_url).rstrip("/") + f"/?share={token}"

def _task_video_path(task_id: str) -> Optional[Path]:
    candidates = [
        REPORTS_DIR / task_id / filename
        for filename in ("execution.mp4", "recording.mp4", "execution.webm")
    ]
    existing = [path for path in candidates if path.exists()]
    if existing:
        return max(existing, key=lambda path: path.stat().st_mtime)
    return None

def _task_video_url(task_id: str) -> Optional[str]:
    video_path = _task_video_path(task_id)
    if video_path:
        return f"/tasks/{task_id}/video?v={int(video_path.stat().st_mtime)}"
    return None

@router.api_route("/tasks/{task_id}/video", methods=["GET", "HEAD"])
async def get_task_video(task_id: str):
    video_path = _task_video_path(task_id)
    if not video_path:
        raise HTTPException(status_code=404, detail="Task video not found")
    media_type = "video/mp4" if video_path.suffix == ".mp4" else "video/webm"
    return FileResponse(
        video_path,
        media_type=media_type,
        headers={"Cache-Control": "no-cache"},
    )

def _new_share_token(db: Session) -> str:
    for _ in range(10):
        token = secrets.token_urlsafe(6).replace("-", "").replace("_", "")[:8]
        if not db.query(Task).filter(Task.share_token == token).first():
            return token
    raise HTTPException(status_code=500, detail="Unable to generate unique share token")

@router.post("/tasks/{task_id}/share-link")
async def create_task_share_link(task_id: str, request: Request, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task: raise HTTPException(status_code=404)
    if task.creator_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to share this mission")

    if not task.share_token:
        task.share_token = _new_share_token(db)
        task.share_created_at = datetime.utcnow()
        db.commit()
    return {
        "status": "success",
        "share_token": task.share_token,
        "share_url": _build_share_url(request, task.share_token),
    }

@router.delete("/tasks/{task_id}/share-link")
async def revoke_task_share_link(task_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task: raise HTTPException(status_code=404)
    if task.creator_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to revoke this mission link")

    task.share_token = None
    task.share_created_at = None
    db.commit()
    return {"status": "success"}

@router.get("/public/tasks/{share_token}")
async def get_public_task_detail(share_token: str, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.share_token == share_token).first()
    if not task: raise HTTPException(status_code=404, detail="Shared mission not found")
    execution_state = db.query(TaskExecutionState).filter(TaskExecutionState.task_id == task.id).first()
    return _task_detail_payload(task, execution_state, include_private=False)

class ExecutionRequest(BaseModel):
    plan_data: Optional[Dict[str, Any]] = None
    enable_uiux: Optional[bool] = None
    language: Optional[str] = None

@router.post("/tasks/{task_id}/execute")
async def run_task(task_id: str, body: ExecutionRequest = Body(...), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task: raise HTTPException(status_code=404)
    
    if task.creator_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to execute this mission")
    
    if task.platform != "web" and task.platform_config:
        try:
            config_data = json.loads(task.platform_config)
            device_id = config_data.get("device_id")
            if device_id:
                await _ensure_mobile_resource_available(device_id)
        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Failed to check mobile resource for execution: {e}")

    task.status = "running"
    if body.plan_data:
        task.plan = json.dumps(body.plan_data)
    if body.enable_uiux is not None:
        task.enable_uiux = body.enable_uiux
    if body.language:
        task.language = body.language
        
    task.started_at = datetime.utcnow()
    db.commit()
    execute_automation_task.delay(task.id)
    return {"status": "dispatched"}

@router.post("/tasks/{task_id}/stop")
async def stop_task(task_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404)
    if task.creator_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to stop this mission")
    if task.status not in {"running", "recovering"}:
        raise HTTPException(status_code=409, detail=f"Mission is {task.status}, not running")

    task.status = "stopped"
    task.finished_at = datetime.utcnow()
    task.failure_reason = "Stopped by user"
    state = db.query(TaskExecutionState).filter(TaskExecutionState.task_id == task_id).first()
    if state:
        state.failure_category = "user_stopped"
        state.last_error = "Stopped by user"
        state.heartbeat_at = datetime.utcnow()
    db.commit()

    try:
        DockerManager.stop_container(task_id)
    except Exception as e:
        logger.error(f"Failed to stop container for task {task_id}: {e}")

    event = {
        "status": "stopped",
        "task_id": task_id,
        "message": "Mission stopped by user",
        "error": "Stopped by user",
    }
    redis_client.set(f"task:{task_id}:latest", json.dumps(event), ex=3600)
    redis_client.publish(f"task:{task_id}:stream", json.dumps(event))
    return {"status": "stopped"}

@router.get("/tasks/{task_id}/report")
async def get_task_report(task_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task: raise HTTPException(status_code=404)
    execution_state = db.query(TaskExecutionState).filter(TaskExecutionState.task_id == task_id).first()
    
    # 4. Official Script Content (Resolve early so it's always available)
    python_source = None
    if task.case_id:
        # Search for the script file
        for group_dir in SCRIPTS_DIR.glob("group_*"):
            for scope in ["shared", "private"]:
                case_dir = group_dir / scope / task.case_id
                f = case_dir / f"test_{task.case_id}.py"
                if f.exists():
                    python_source = f.read_text(encoding="utf-8")
                    break
            if python_source: break
    
    # Fallback: Generate code on-the-fly for dynamic missions (Lego-based)
    if not python_source and task.plan:
        try:
            plan_data = json.loads(task.plan)
            steps = []
            if isinstance(plan_data, list):
                steps = plan_data
            elif isinstance(plan_data, dict):
                steps = plan_data.get("steps", [])
                
            if steps:
                python_source = generate_script_from_steps(f"Preview: {task.goal}", task.url, task.id, steps, db)
        except:
            pass

    task_dir = REPORTS_DIR / task_id
    if not task_dir.exists():
        return {
            "history": [],
            "uiux": None,
            "timeline": [],
            "python_source": python_source,
            "external_id": task.external_id,
            "status": task.status,
            "video_url": _task_video_url(task.id) or task.video_url,
            "execution_state": execution_state_to_summary(execution_state),
        }
    
    history = []
    # 1. Primary: Reconstruct from execution_timeline.json + live screenshots
    timeline_path = task_dir / "execution_timeline.json"
    if timeline_path.exists():
        try:
            timeline_data = json.loads(timeline_path.read_text(encoding="utf-8"))
            for i, entry in enumerate(timeline_data):
                # live_1 corresponds to timeline[0], and so on
                img_path = task_dir / f"live_{i+1}.png"
                if not img_path.exists(): continue
                
                try:
                    b64_data = base64.b64encode(img_path.read_bytes()).decode('utf-8')
                    action = entry.get("action", "unknown")
                    params = entry.get("params", {})
                    thought = entry.get("thought", "N/A")
                    
                    if action == "lego":
                        lego_name = params.get("action", "unknown_lego")
                        lego_params = params.get("params", {})
                        param_str = ", ".join([f"{k}: {v}" for k, v in lego_params.items()])
                        action_display = f"{lego_name}"
                        desc_display = param_str if param_str else f"Step {i+1}"
                    else:
                        target = params.get("locator") or params.get("url") or params.get("direction") or "N/A"
                        action_display = f"{action} -> {target}"
                        desc_display = f"Step {i+1}"
                    
                    history.append({
                        "action": action_display,
                        "desc": desc_display,
                        "thought": thought,
                        "screenshot": b64_data,
                        "has_crop": False,
                        "step_num": i,
                        "timestamp": entry.get("timestamp", "0.0")
                    })
                except: continue
        except: pass

    # 2. Fallback: Old step_*_pre.png pattern
    if not history:
        pre_images = sorted(list(task_dir.glob("step_*_pre.png")), key=lambda x: int(x.name.split('_')[1]))
        for img_path in pre_images:
            step_num = img_path.name.split('_')[1]
            action_img_path = task_dir / f"step_{step_num}_action.png"
            target_img = action_img_path if action_img_path.exists() else img_path
            
            try:
                b64_data = base64.b64encode(target_img.read_bytes()).decode('utf-8')
                thought = "N/A"
                action = f"Step {int(step_num)+1}"
                json_path = task_dir / f"step_{step_num}_decision.json"
                if json_path.exists():
                    data = json.loads(json_path.read_text(encoding="utf-8"))
                    thought = data.get("thought", data.get("explanation", "N/A"))
                    action = f"{data.get('action')} -> {data.get('element_name') or data.get('element_ref') or 'N/A'}"

                history.append({
                    "action": action,
                    "desc": "Visual state capture",
                    "thought": thought,
                    "screenshot": b64_data,
                    "has_crop": (task_dir / f"elements/step_{step_num}_crop.png").exists(),
                    "step_num": step_num,
                    "timestamp": datetime.fromtimestamp(img_path.stat().st_mtime).strftime("%H:%M:%S")
                })
            except: continue

    # 3. Fallback: step_{idx}_{a}.png pattern (intermediate v2)
    if not history:
        step_images = sorted(list(task_dir.glob("step_*_*.png")), key=lambda x: x.name)
        for i, img_path in enumerate(step_images):
            try:
                b64_data = base64.b64encode(img_path.read_bytes()).decode('utf-8')
                history.append({
                    "action": "Action",
                    "desc": f"Sub-step {i+1}",
                    "thought": "N/A",
                    "screenshot": b64_data,
                    "has_crop": False,
                    "step_num": i,
                    "timestamp": datetime.fromtimestamp(img_path.stat().st_mtime).strftime("%H:%M:%S")
                })
            except: continue

    uiux_report = None
    uiux_path = task_dir / "ui_verification_report.json"
    if uiux_path.exists():
        try:
            uiux_report = json.loads(uiux_path.read_text(encoding="utf-8"))
        except: pass

    timeline = []
    timeline_path = task_dir / "execution_timeline.json"
    if timeline_path.exists():
        try:
            timeline = json.loads(timeline_path.read_text(encoding="utf-8"))
        except: pass

    return {
        "history": history, 
        "uiux": uiux_report, 
        "timeline": timeline,
        "python_source": python_source,
        "external_id": task.external_id,
        "status": task.status,
        "video_url": _task_video_url(task.id) or task.video_url,
        "execution_state": execution_state_to_summary(execution_state),
    }

@router.get("/public/tasks/{share_token}/report")
async def get_public_task_report(share_token: str, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.share_token == share_token).first()
    if not task: raise HTTPException(status_code=404, detail="Shared mission not found")
    report = await get_task_report(task.id, db, current_user=None)
    report["external_id"] = None
    report["python_source"] = None
    return report
from app.engine.compiler.lego_forge import LegoForge, ExtractionRequest

@router.post("/compiler/extract")
async def extract_to_lego(req: ExtractionRequest, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin(current_user)
    # Timeline now contains high-quality reactive locators, no need for raw log injection.
    result = await LegoForge.extract_to_code(req)
    if result.get("status") == "error":
        raise HTTPException(status_code=500, detail=result.get("message"))
    
    # Reload registry to pick up the new block in the UI
    registry.reload()
    return result

@router.get("/lego/registry")
async def list_legos(db: Session = Depends(get_db)):
    # 1. From Database (MetaTestCases)
    db_legos = db.query(MetaTestCase).all()
    results = []
    for l in db_legos:
        try:
            steps = json.loads(l.steps_json) if l.steps_json and l.steps_json.strip() else {}
        except:
            steps = {}
        results.append({
            "id": l.id,
            "name": l.name,
            "source": "database",
            "type": l.type,
            "tags": l.tags.split(",") if l.tags else [],
            "steps": steps
        })
        
    # 2. From Code Registry (Service Actions)
    registry.reload()
    from app.core.database import MobileApp
    ios_app_names = [
        app.name
        for app in db.query(MobileApp).filter(MobileApp.platform == "ios").order_by(MobileApp.name).all()
    ]

    code_blocks = registry.get_available_blocks()
    for b in code_blocks:
        parameters = b["parameters"]
        if b["action"].startswith("mobile.") and "app_name" in parameters and ios_app_names:
            parameters = dict(parameters)
            parameters["app_name"] = dict(parameters["app_name"])
            parameters["app_name"]["enum"] = ios_app_names

        results.append({
            "id": f"code.{b['action']}",
            "name": b['action'],
            "source": "code",
            "type": "action",
            "tags": ["SYSTEM", b['action'].split('.')[0].upper()],
            "parameters": parameters,
            "steps": {"parameters": parameters},
            "description": b['description']
        })
        
    return results

@router.get("/cases")
async def list_cases(db: Session = Depends(get_db), current_user: User = Depends(get_current_user), meta_only: bool = False):
    group_ids = [g.id for g in current_user.groups]
    query = db.query(ComposedTestCase)
    if current_user.role != "admin":
        query = query.filter(ComposedTestCase.group_id.in_(group_ids))
    if meta_only:
        query = query.filter(ComposedTestCase.tags.contains("meta"))
    else:
        query = query.filter(or_(ComposedTestCase.tags.is_(None), ~ComposedTestCase.tags.contains("batch")))
    cases = query.all()
    return [{
        "id": c.id, "name": c.name, "url": c.url, "goal": c.goal,
        "tags": c.tags.split(",") if c.tags else [],
        "enable_uiux": c.enable_uiux, "is_disabled": c.is_disabled, "language": c.language,
        "steps_json": c.steps_json,
        "creator": c.creator.username if c.creator else "System",
        "group_name": c.group.name if c.group else "Global",
        "created_at": c.created_at.isoformat()
    } for c in cases]

@router.put("/cases/{case_id}")
async def update_case(case_id: str, data: dict = Body(...), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    case = db.query(ComposedTestCase).filter(ComposedTestCase.id == case_id).first()
    if not case: raise HTTPException(status_code=404)
    summary = []
    if data.get("name") and data["name"] != case.name: summary.append(f"Name changed to {data['name']}")
    if data.get("steps_json") and data["steps_json"] != case.steps_json: summary.append("Logic steps updated")
    for k, v in data.items():
        if hasattr(case, k):
            if k == "tags" and isinstance(v, list): v = ",".join(v)
            setattr(case, k, v)
    if summary:
        db.add(TestCaseHistory(case_id=case_id, user_id=current_user.id, change_summary="; ".join(summary)))
    db.commit()
    # Update official script for Allure support
    generate_case_script(case, db)
    return {"status": "success"}

@router.patch("/cases/{case_id}/toggle-status")
async def toggle_case_status(case_id: str, db: Session = Depends(get_db)):
    case = db.query(ComposedTestCase).filter(ComposedTestCase.id == case_id).first()
    if not case: raise HTTPException(status_code=404)
    case.is_disabled = not case.is_disabled
    db.commit()
    return {"status": "success", "is_disabled": case.is_disabled}

@router.delete("/cases/{case_id}")
async def delete_case(case_id: str, db: Session = Depends(get_db)):
    case = db.query(ComposedTestCase).filter(ComposedTestCase.id == case_id).first()
    if not case: raise HTTPException(status_code=404)
    db.delete(case)
    db.commit()
    return {"status": "success"}

@router.get("/cases/{case_id}/history")
async def get_case_history(case_id: str, db: Session = Depends(get_db)):
    history = db.query(TestCaseHistory).filter(TestCaseHistory.case_id == case_id).order_by(TestCaseHistory.created_at.desc()).all()
    return [{"user": h.user.username, "summary": h.change_summary, "at": h.created_at.isoformat()} for h in history]

@router.get("/cases/{case_id}/source")
async def get_case_source(case_id: str, db: Session = Depends(get_db)):
    case = db.query(ComposedTestCase).filter(ComposedTestCase.id == case_id).first()
    if not case: raise HTTPException(status_code=404)
    
    source = None
    for group_dir in SCRIPTS_DIR.glob("group_*"):
        for scope in ["shared", "private"]:
            case_dir = group_dir / scope / case_id
            f = case_dir / f"test_{case_id}.py"
            if f.exists():
                source = f.read_text(encoding="utf-8")
                break
            # Fallback to direct file
            f = group_dir / scope / f"{case_id}.py"
            if f.exists():
                source = f.read_text(encoding="utf-8")
                break
        if source: break
    
    # If file doesn't exist, generate it on-the-fly
    if not source:
        try:
            steps = json.loads(case.steps_json)
            if not isinstance(steps, list) and isinstance(steps, dict):
                steps = steps.get("steps", [])
            source = generate_script_from_steps(case.name, case.url, case_id, steps, db)
        except:
            source = "# Failed to generate source preview"
        
    return {"source": source}

@router.post("/compiler/preview")
async def preview_script(req: dict = Body(...), db: Session = Depends(get_db)):
    name = req.get("name", "Preview")
    url = req.get("url", "http://10.160.13.190")
    steps = req.get("steps", [])
    
    source = generate_script_from_steps(name, url, "preview", steps, db)
    return {"source": source}

@router.get("/cases/{case_id}/runs")
async def get_case_runs(case_id: str, db: Session = Depends(get_db)):
    runs = db.query(TestCaseRun).filter(TestCaseRun.case_id == case_id).order_by(TestCaseRun.created_at.desc()).limit(20).all()
    return [{
        "run_id": r.id,
        "status": r.status,
        "created_at": r.created_at.isoformat(),
        "started_at": r.started_at.isoformat() if r.started_at else None,
        "finished_at": r.finished_at.isoformat() if r.finished_at else None,
        "report_url": r.report_url,
        "failure_reason": r.failure_reason
    } for r in runs]

class GenerateRequest(BaseModel):
    prompt: str
    history: Optional[List[Dict[str, str]]] = []
    url: Optional[str] = "http://10.160.13.190"
    group_id: Optional[int] = None
    config_map_id: Optional[int] = None
    platform: Optional[str] = "web"

@router.post("/test-cases/generate")
async def generate_steps(req: GenerateRequest):
    session_id = f"gen_{uuid.uuid4().hex[:8]}"
    from app.engine.worker import generate_test_case_task
    generate_test_case_task.delay(req.prompt, req.history, session_id, req.url, req.group_id, req.config_map_id, req.platform)
    return {"session_id": session_id}

@router.get("/test-cases/result/{session_id}")
async def get_generation_result(session_id: str):
    data = redis_client.get(f"test_case:session:{session_id}")
    if not data:
        return {"status": "processing"}
    return json.loads(data)

def _batch_target_payload(target: BatchTestTarget) -> Dict[str, Any]:
    status = target.status or "New"
    domain_context = {}
    if getattr(target, "domain_context_json", None):
        try:
            domain_context = json.loads(target.domain_context_json)
        except Exception:
            domain_context = {}
    return {
        "id": target.id,
        "title": target.title,
        "content": target.content,
        "source_type": getattr(target, "source_type", None) or "manual",
        "test_steps": json.loads(target.steps_json) if target.steps_json else [],
        "domain_context": domain_context,
        "project": target.group.name if target.group else "Global",
        "group_id": target.group_id,
        "reviewer": target.reviewer.username if target.reviewer else "",
        "reviewer_id": target.reviewer_id,
        "status": status,
        "failure_reason": target.failure_reason,
        "case_id": target.case_id,
        "created_at": target.created_at.isoformat() if target.created_at else None,
        "updated_at": target.updated_at.isoformat() if target.updated_at else None,
    }

def _assert_group_access(group_id: int, current_user: User):
    user_group_ids = [g.id for g in current_user.groups]
    if current_user.role != "admin" and group_id not in user_group_ids:
        raise HTTPException(status_code=403, detail="You do not have permission for this project.")

def _ensure_case_for_batch_target(target: BatchTestTarget, db: Session, current_user: User) -> str:
    if target.case_id:
        case = db.query(ComposedTestCase).filter(ComposedTestCase.id == target.case_id).first()
        if case:
            case.name = target.title or case.name
            case.goal = target.content
            case.steps_json = target.steps_json or case.steps_json
            generate_case_script(case, db)
            return case.id

    case_id = f"case_{uuid.uuid4().hex[:8]}"
    case = ComposedTestCase(
        id=case_id,
        name=target.title or f"Batch Target {target.id}",
        url="http://10.160.13.190",
        goal=target.content,
        group_id=target.group_id,
        platform="web",
        enable_uiux=True,
        language="English",
        steps_json=target.steps_json or "[]",
        creator_id=current_user.id,
        tags="batch",
    )
    db.add(case)
    db.flush()
    generate_case_script(case, db)
    target.case_id = case_id
    return case_id

@router.get("/test-cases/batch/targets")
async def list_batch_test_targets(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    query = db.query(BatchTestTarget)
    if current_user.role != "admin":
        group_ids = [g.id for g in current_user.groups]
        query = query.filter(BatchTestTarget.group_id.in_(group_ids))
    targets = query.order_by(BatchTestTarget.created_at.desc()).all()
    return [_batch_target_payload(t) for t in targets]

@router.post("/test-cases/batch/targets")
async def create_batch_test_target(
    content: str = Body(...),
    group_id: int = Body(...),
    source_type: str = Body("manual"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    content = content.strip()
    if not content:
        raise HTTPException(status_code=400, detail="Content is required")
    _assert_group_access(group_id, current_user)

    target = BatchTestTarget(
        title=content[:80],
        content=content,
        source_type=source_type or "manual",
        group_id=group_id,
        creator_id=current_user.id,
        status="New",
    )
    db.add(target)
    db.commit()
    db.refresh(target)
    from app.engine.worker import generate_batch_test_target_task
    generate_batch_test_target_task.delay(target.id)
    return _batch_target_payload(target)

@router.post("/test-cases/batch/generate")
async def generate_batch_test_cases(
    file: UploadFile = File(...),
    group_id: Optional[str] = Form(None),
    content: Optional[str] = Form(None),
    source_type: str = Form("oriole"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if not group_id or group_id.lower() == "null":
        raise HTTPException(status_code=400, detail="Project is required")
    final_group_id = int(group_id)
    _assert_group_access(final_group_id, current_user)

    items = []
    if file and file.filename:
        raw = await file.read()
        if raw:
            from app.engine.worker import _extract_batch_source_items
            items.extend(_extract_batch_source_items(file.filename, base64.b64encode(raw).decode("ascii"), source_type))
    if content:
        items.extend([line.strip() for line in content.splitlines() if line.strip()])
    items = [item for item in items if item.strip()][:200]
    if not items:
        raise HTTPException(status_code=400, detail="No test targets found")

    targets = []
    for item in items:
        target = BatchTestTarget(
            title=item[:80],
            content=item,
            source_type=source_type or "manual",
            group_id=final_group_id,
            creator_id=current_user.id,
            status="New",
        )
        db.add(target)
        targets.append(target)
    db.commit()

    from app.engine.worker import generate_batch_test_target_task
    for target in targets:
        db.refresh(target)
        generate_batch_test_target_task.delay(target.id)
    return {"status": "success", "created": len(targets), "items": [_batch_target_payload(t) for t in targets]}

@router.get("/test-cases/batch/result/{session_id}")
async def get_batch_test_case_result(session_id: str):
    data = redis_client.get(f"batch_test_cases:session:{session_id}")
    if not data:
        return {"status": "processing", "completed": 0, "total": 0, "cases": []}
    return json.loads(data)

@router.put("/test-cases/batch/targets/{target_id}")
async def update_batch_test_target(
    target_id: int,
    data: Dict[str, Any] = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    target = db.query(BatchTestTarget).filter(BatchTestTarget.id == target_id).first()
    if not target:
        raise HTTPException(status_code=404)
    _assert_group_access(target.group_id, current_user)

    if "title" in data:
        target.title = str(data["title"])[:160]
    if "content" in data:
        target.content = str(data["content"])
    if "test_steps" in data:
        target.steps_json = json.dumps(data["test_steps"] or [])
    if "status" in data:
        status_value = data["status"]
        if status_value not in {"New", "Pending", "Approved", "Denied"}:
            raise HTTPException(status_code=400, detail="Invalid status")
        if status_value == "Approved" and not json.loads(target.steps_json or "[]"):
            raise HTTPException(status_code=400, detail="Cannot approve a target without test steps.")
        target.status = status_value
        target.reviewer_id = current_user.id
    db.flush()
    db.commit()
    db.refresh(target)
    return _batch_target_payload(target)

@router.post("/test-cases/batch/targets/{target_id}/regenerate")
async def regenerate_batch_test_target(
    target_id: int,
    data: Dict[str, Any] = Body(default={}),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    target = db.query(BatchTestTarget).filter(BatchTestTarget.id == target_id).first()
    if not target:
        raise HTTPException(status_code=404)
    _assert_group_access(target.group_id, current_user)
    regeneration_mode = data.get("mode") if isinstance(data, dict) else None
    target.status = "New"
    target.steps_json = None
    target.failure_reason = None
    db.commit()
    from app.engine.worker import generate_batch_test_target_task
    generate_batch_test_target_task.delay(target.id, regeneration_mode=regeneration_mode)
    return _batch_target_payload(target)

@router.delete("/test-cases/batch/targets")
async def delete_batch_test_targets(
    ids: List[int] = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    targets = db.query(BatchTestTarget).filter(BatchTestTarget.id.in_(ids)).all()
    deleted = 0
    for target in targets:
        _assert_group_access(target.group_id, current_user)
        db.delete(target)
        deleted += 1
    db.commit()
    return {"status": "success", "deleted": deleted}

@router.post("/test-cases/batch/save")
async def save_batch_test_cases(
    cases: List[Dict[str, Any]] = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    raise HTTPException(
        status_code=410,
        detail="Batch planner targets are not saved to the Test Cases library. Execute approved targets from the planner instead.",
    )

@router.post("/test-cases/batch/execute")
async def execute_batch_cases(
    target_ids: List[int] = Body(...),
    url: Optional[str] = Body(None),
    credential_id: Optional[int] = Body(None),
    config_map_id: Optional[int] = Body(None),
    platform: Optional[str] = Body(None),
    platform_config: Optional[str] = Body(None),
    enable_uiux: Optional[bool] = Body(None),
    language: Optional[str] = Body(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if not target_ids:
        raise HTTPException(status_code=400, detail="Select at least one approved target.")
    run_ids = []
    if config_map_id:
        config_map = db.query(ConfigMap).filter(ConfigMap.id == config_map_id).first()
        if not config_map:
            raise HTTPException(status_code=404, detail="Config Map not found")
        _assert_group_access(config_map.group_id, current_user)

    for target_id in target_ids:
        target = db.query(BatchTestTarget).filter(BatchTestTarget.id == target_id).first()
        if not target:
            raise HTTPException(status_code=404, detail=f"Batch target not found: {target_id}")
        _assert_group_access(target.group_id, current_user)
        if config_map_id and config_map.group_id != target.group_id:
            raise HTTPException(status_code=400, detail="Config Map must belong to the selected batch target project.")
        if target.status != "Approved":
            raise HTTPException(status_code=400, detail=f"Target must be approved before execution: {target.title}")
        if not json.loads(target.steps_json or "[]"):
            raise HTTPException(status_code=400, detail=f"Target has no generated test steps: {target.title}")

        case_id = _ensure_case_for_batch_target(target, db, current_user)
        case = db.query(ComposedTestCase).filter(ComposedTestCase.id == case_id).first()
        if case.is_disabled:
            raise HTTPException(status_code=400, detail=f"Test case is disabled: {case.name}")

        final_platform = platform or case.platform or "web"
        final_platform_config = platform_config or case.platform_config
        case.platform = final_platform
        if platform_config is not None:
            case.platform_config = platform_config
        if enable_uiux is not None:
            case.enable_uiux = enable_uiux
        if language:
            case.language = language
        if url:
            case.url = url

        if final_platform != "web" and final_platform_config:
            try:
                config_data = json.loads(final_platform_config)
                device_id = config_data.get("device_id")
                if device_id:
                    await _ensure_mobile_resource_available(device_id)
            except HTTPException:
                raise
            except Exception as e:
                logger.error(f"Failed to check mobile resource: {e}")

        generate_case_script(case, db)
        run_id = f"run_{uuid.uuid4().hex[:8]}"
        new_run = TestCaseRun(
            id=run_id,
            case_id=case.id,
            url=url or case.url,
            status="pending",
            creator_id=current_user.id,
            group_id=case.group_id,
            credential_id=credential_id,
            platform_config=final_platform_config,
        )
        db.add(new_run)
        run_ids.append(run_id)

    db.commit()
    from app.engine.worker import execute_test_case_task
    for run_id in run_ids:
        execute_test_case_task.delay(run_id)

    return {"status": "dispatched", "run_ids": run_ids}

@router.post("/test-cases")
async def create_composed_case(name: str = Body(...), url: str = Body(...), group_id: int = Body(...), goal: str = Body("Craft Space Composition"), platform: str = Body("web"), platform_config: Optional[str] = Body(None), enable_uiux: bool = Body(True), language: str = Body("English"), steps_json: str = Body(...), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    case_id = f"case_{uuid.uuid4().hex[:8]}"
    new_case = ComposedTestCase(id=case_id, name=name, url=url, goal=goal, group_id=group_id, platform=platform, platform_config=platform_config, enable_uiux=enable_uiux, language=language, steps_json=steps_json, creator_id=current_user.id)
    db.add(new_case); db.commit()
    # Generate official script for Allure support
    generate_case_script(new_case, db)
    return {"status": "success", "id": case_id}

@router.delete("/scripts/{script_id}")
async def delete_script(script_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Search for the script in all group directories
    deleted = False
    for group_dir in SCRIPTS_DIR.glob("group_*"):
        for scope in ["shared", "private"]:
            d = group_dir / scope
            if scope == "private": d = d / current_user.username
            f = d / f"{script_id}.json"
            if f.exists():
                # Delete associated python script
                py_f = f.with_suffix(".py")
                if py_f.exists(): py_f.unlink()
                # Delete associated asset directory
                asset_dir = d / script_id
                if asset_dir.exists() and asset_dir.is_dir():
                    shutil.rmtree(asset_dir)
                f.unlink()
                deleted = True
                break
        if deleted: break
    
    if not deleted: raise HTTPException(status_code=404, detail="Script not found")
    return {"status": "success"}

@router.post("/tasks/{task_id}/save_case")
async def save_task_as_case(task_id: str, data: dict = Body(...), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task: raise HTTPException(status_code=404)

    # 1. Create the permanent library record
    case_id = f"case_{uuid.uuid4().hex[:8]}"
    new_case = ComposedTestCase(
        id=case_id,
        name=data.get("name", f"Case from {task_id}"),
        url=task.url,
        goal=task.goal,
        platform=task.platform,
        platform_config=task.platform_config,
        enable_uiux=task.enable_uiux,
        language=task.language,
        steps_json=task.plan,
        creator_id=current_user.id,
        group_id=task.group_id
    )
    db.add(new_case)

    # 2. Mark the mission as ACHIEVED
    task.status = "achieved"

    # 3. Add to Audit History
    db.add(TestCaseHistory(case_id=case_id, user_id=current_user.id, change_summary=f"Mission achieved and registered from Task {task_id}"))

    db.commit()

    # 4. Generate the official script for this case
    script_id = case_id
    base_dir = SCRIPTS_DIR / f"group_{task.group_id}" / "shared"
    case_dir = base_dir / script_id
    base_dir.mkdir(parents=True, exist_ok=True)
    case_dir.mkdir(parents=True, exist_ok=True)

    case_name = data.get("name", f"Archived Case {task_id}")
    steps = data.get("steps", [])
    
    # Copy images and prepare steps
    refined_steps = []
    for i, s in enumerate(steps):
        step_data = {
            "step_number": i + 1,
            "description": s["description"],
            "action": s.get("action", "click"),
            "element_name": s.get("element_name"),
            "expected_result": "Success"
        }
        orig_step_num = s.get("step_num")
        if orig_step_num is not None:
            src_crop = REPORTS_DIR / task_id / "elements" / f"step_{orig_step_num}_crop.png"
            if src_crop.exists():
                dest_crop = case_dir / f"step_{i}.png"
                shutil.copy(src_crop, dest_crop)
                step_data["crop_image"] = f"step_{i}.png"
        
        refined_steps.append(step_data)

    case_data = {
        "task_id": script_id,
        "goal": case_name,
        "url": task.url,
        "group_id": task.group_id,
        "group_name": task.group.name,
        "creator": current_user.username,
        "plan": {"test_case_name": case_name, "steps": refined_steps},
        "created_at": datetime.utcnow().isoformat()
    }
    
    # Save JSON metadata in the main scripts folder and case folder
    json_content = json.dumps(case_data, indent=2)
    (base_dir / f"{script_id}.json").write_text(json_content, encoding="utf-8")
    (case_dir / f"{script_id}.json").write_text(json_content, encoding="utf-8")
    
    # Generate conftest.py for consistency
    conftest_content = f"""import pytest
import json
import os

@pytest.fixture
def config():
    config_path = os.path.join(os.path.dirname(__file__), "{script_id}.json")
    if os.path.exists(config_path):
        with open(config_path, "r") as f:
            return json.load(f)
    return {{}}
"""
    (case_dir / "conftest.py").write_text(conftest_content, encoding="utf-8")

    # Generate Python Script (Visual Regression Mode)
    py_content = f"""import os
import cv2
import numpy as np
import time
import allure
import pytest
from playwright.sync_api import sync_playwright

class VisualRunner:
    def __init__(self, page, assets_dir):
        self.page = page
        self.assets_dir = assets_dir
        
    def find_and_act(self, img_name, action="click", text=None):
        img_path = os.path.join(self.assets_dir, img_name)
        if not os.path.exists(img_path): 
            print(f"  [Error] Asset not found: {{img_name}}")
            allure.attach(f"Asset not found: {{img_name}}", name="Error", attachment_type=allure.attachment_type.TEXT)
            return False
        
        # Take screenshot and find template
        screen_bytes = self.page.screenshot()
        allure.attach(screen_bytes, name=f"Before {{action}} on {{img_name}}", attachment_type=allure.attachment_type.PNG)
        
        nparray = np.frombuffer(screen_bytes, np.uint8)
        screen_img = cv2.imdecode(nparray, cv2.IMREAD_COLOR)
        template = cv2.imread(img_path, cv2.IMREAD_COLOR)
        
        res = cv2.matchTemplate(screen_img, template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)
        
        if max_val > 0.8:
            h, w = template.shape[:2]
            cx, cy = max_loc[0] + w // 2, max_loc[1] + h // 2
            print(f"  [Match] Found at ({{cx}}, {{cy}}) with confidence {{max_val:.2f}}")
            self.page.mouse.click(cx, cy)
            if action == "input" and text:
                self.page.keyboard.type(text)
            
            # Post-action screenshot
            time.sleep(0.5)
            post_bytes = self.page.screenshot()
            allure.attach(post_bytes, name=f"After {{action}} on {{img_name}}", attachment_type=allure.attachment_type.PNG)
            return True
        
        print(f"  [Miss] No match found. Best confidence: {{max_val:.2f}}")
        allure.attach(f"No match found for {{img_name}}. Best confidence: {{max_val:.2f}}", name="Failure Detail", attachment_type=allure.attachment_type.TEXT)
        return False

@allure.title("{case_name}")
def test_run_case(config):
    # assets are in the same folder
    assets = os.path.dirname(__file__)
    print(f"--- Starting Case: {case_name} ---")
    target_url = config.get("url") or os.getenv("TARGET_URL") or "{task.url}"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(ignore_https_errors=True, viewport={{"width": 1920, "height": 1080}})
        page = context.new_page()
        page.goto(target_url)
        runner = VisualRunner(page, assets)
"""
    for i, s in enumerate(refined_steps):
        desc = s['description'].replace("'", "\\'")
        py_content += f"        with allure.step('{desc}'):\n"
        py_content += f"            print('\\nStep {i+1}: {desc}')\n"
        if "crop_image" in s:
            py_content += f"            success = runner.find_and_act('{s['crop_image']}', action='{s.get('action','click')}')\n"
            py_content += f"            if not success: pytest.fail('Failed to find visual target {s['crop_image']}')\n"
        else:
            if "wait" in s['description'].lower():
                py_content += "            time.sleep(5)\n"
                py_content += "            print('  [Wait] Finished 5s delay.')\n"
        py_content += "            page.wait_for_timeout(1000)\n"
            
    py_content += "\n        print('\\n--- Case Execution Finished ---')\n        browser.close()\n\nif __name__ == '__main__':\n    import pytest\n    pytest.main([__file__, '--alluredir=./allure-results'])"
    (case_dir / f"test_{script_id}.py").write_text(py_content, encoding="utf-8")
    
    return {"status": "success", "case_id": case_id}

@router.post("/tasks/{task_id}/steps/{step_num}/save_material")
async def save_step_material(task_id: str, step_num: str, name: str = Body(..., embed=True), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task: raise HTTPException(status_code=404)
    
    src_img = REPORTS_DIR / task_id / "elements" / f"step_{step_num}_crop.png"
    if not src_img.exists(): raise HTTPException(status_code=404, detail="Crop image not found")
    
    # Save to group shared library
    dest_dir = LIB_DIR / f"group_{task.group_id}" / "shared"
    dest_dir.mkdir(parents=True, exist_ok=True)
    
    safe_name = "".join([c if c.isalnum() else "_" for c in name])
    dest_img = dest_dir / f"{safe_name}.png"
    dest_json = dest_dir / f"{safe_name}.json"
    
    shutil.copy(src_img, dest_img)
    dest_json.write_text(json.dumps({"name": name, "created_at": datetime.now().isoformat()}))
    
    return {"status": "success"}

@router.delete("/tasks/{task_id}")
async def delete_task(task_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task: raise HTTPException(status_code=404)
    if task.creator_id != current_user.id and current_user.role != "admin": raise HTTPException(status_code=403)
    db.delete(task); db.commit()
    
    # Cleanup task reports
    task_dir = REPORTS_DIR / task_id
    if task_dir.exists() and task_dir.is_dir():
        shutil.rmtree(task_dir)
        
    return {"status": "success"}

@router.delete("/history/case/{case_id}")
async def delete_case_history(case_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Check if case exists if not legacy
    if case_id != "legacy":
        case = db.query(ComposedTestCase).filter(ComposedTestCase.id == case_id).first()
        if not case: raise HTTPException(status_code=404, detail="Test case not found")
        
    # Get all tasks for this case
    if case_id == "legacy":
        tasks = db.query(Task).filter(Task.case_id == None).all()
    else:
        tasks = db.query(Task).filter(Task.case_id == case_id).all()
        
    for task in tasks:
        # Permission check: Only owner or admin can delete
        if task.creator_id != current_user.id and current_user.role != "admin":
            continue # Skip tasks user doesn't own

        db.delete(task)

        # Cleanup reports
        task_dir = REPORTS_DIR / task.id
        if task_dir.exists() and task_dir.is_dir():
            shutil.rmtree(task_dir)
            
    db.commit()
    return {"status": "success"}

import httpx

@router.post("/tasks/{task_id}/replan")
async def replan_task(task_id: str, request: Request, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """Replan a task - reset to planning status with optional config updates"""
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if task.creator_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")

    # Parse request body
    try:
        body = await request.json()
    except:
        body = {}

    # Update task configuration from request body
    if body:
        try:
            if 'url' in body:
                task.url = body['url']
            if 'mission' in body:
                task.mission = body['mission']
            if 'goal' in body:
                task.goal = body['goal']
            if 'enable_uiux' in body:
                task.enable_uiux = body['enable_uiux']
            if 'is_public' in body:
                task.is_public = body['is_public']
            if 'group_id' in body:
                task.group_id = body['group_id']
            if 'credential_id' in body:
                task.credential_id = body['credential_id']
            if 'config_map_id' in body:
                task.config_map_id = body['config_map_id']
            if 'generation_mode' in body:
                task.generation_mode = body['generation_mode']
        except Exception as e:
            logger.error(f"Error updating task config: {e}")

    task.status = "planning"
    task.plan = None
    task.started_at = datetime.utcnow()  # Reset to now so timeout calculation starts fresh
    task.finished_at = None
    task.heartbeat_at = None
    task.failure_reason = None
    db.commit()

    # Dispatch planning task to worker
    try:
        from app.engine.worker import generate_planning_task
        generate_planning_task.delay(task.url, task.goal, task.id, task.generation_mode)
    except Exception as e:
        logger.error(f"Failed to dispatch planning task: {e}")
        # Still return success since DB update worked

    return {"status": "replan_dispatched"}

def generate_script_from_steps(name: str, url: str, script_id: str, steps: list, db: Session) -> str:
    """Generates the Python script content from logical steps."""
    case_name = name or f"Test Case {script_id}"
    base_url = url or "https://auto-core.qa.fortinet-us.com"
    
    # Pre-scan for used schemas to generate direct imports
    from app.engine.soar.registry import registry
    used_schemas = {} # {service_name: set(schema_names)}
    for s in steps:
        action = s.get('action') or s.get('action_name')
        if action and '.' in action:
            svc_name = action.split('.')[0]
            if action in registry._actions:
                schema_cls = registry._actions[action]['schema']
                if schema_cls:
                    if svc_name not in used_schemas: used_schemas[svc_name] = set()
                    used_schemas[svc_name].add(schema_cls.__name__)

    schema_imports = ""
    for svc, schemas in used_schemas.items():
        schema_imports += f"from app.engine.soar.schemas.{svc} import {', '.join(schemas)}\n"

    py_content = f"""import os
import cv2
import numpy as np
import time
import allure
import json
import asyncio
import pytest
from playwright.async_api import async_playwright
from app.engine.soar.core.driver.playwright_driver import PlaywrightDriver

# Directly import SOAR services for better readability and grouping
from app.engine.soar.services.web import WebPortalService
from app.engine.soar.services.fgt import FgtWebService
from app.engine.soar.services.fic import FICService

# Directly import Request Schemas for explicit parameterization
{schema_imports}
class CaseRunner:
    def __init__(self, page, assets_dir, task_id):
        self.page = page
        self.assets_dir = assets_dir
        self.driver = PlaywrightDriver(task_id)
        self.driver.page = page 
        
        # Initialize SOAR services
        self.web = WebPortalService(self.driver)
        self.fgt = FgtWebService(self.driver)
        self.fic = FICService(self.driver)
        
    def find_and_act(self, img_name, action="click", text=None):
        img_path = os.path.join(self.assets_dir, img_name)
        if not os.path.exists(img_path): 
            allure.attach(f"Asset not found: {{img_name}}", name="Error", attachment_type=allure.attachment_type.TEXT)
            return False
        
        screen_bytes = self.page.screenshot()
        allure.attach(screen_bytes, name=f"Before {{action}} on {{img_name}}", attachment_type=allure.attachment_type.PNG)
        
        nparray = np.frombuffer(screen_bytes, np.uint8)
        screen_img = cv2.imdecode(nparray, cv2.IMREAD_COLOR)
        template = cv2.imread(img_path, cv2.IMREAD_COLOR)
        
        res = cv2.matchTemplate(screen_img, template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)
        
        if max_val > 0.8:
            h, w = template.shape[:2]
            cx, cy = max_loc[0] + w // 2, max_loc[1] + h // 2
            self.page.mouse.click(cx, cy)
            if action == "input" and text:
                self.page.keyboard.type(text)
            
            time.sleep(0.5)
            post_bytes = self.page.screenshot()
            allure.attach(post_bytes, name=f"After {{action}} on {{img_name}}", attachment_type=allure.attachment_type.PNG)
            return True
        
        allure.attach(f"No match found for {{img_name}}. Best confidence: {{max_val:.2f}}", name="Failure Detail", attachment_type=allure.attachment_type.TEXT)
        return False

async def attach_failure_screenshot(page, name="Failure screenshot"):
    try:
        screenshot = await page.screenshot(full_page=True)
        allure.attach(screenshot, name=name, attachment_type=allure.attachment_type.PNG)
    except Exception as screenshot_error:
        allure.attach(str(screenshot_error), name="Failure screenshot capture error", attachment_type=allure.attachment_type.TEXT)

@allure.title("{case_name}")
def test_run_case(config):
    asyncio.run(_run_case(config))

async def _run_case(config):
    # assets are in the same folder
    assets = os.path.dirname(__file__)
    target_url = config.get("url") or os.getenv("TARGET_URL") or "{base_url}"
    task_id = os.getenv("TASK_ID") or config.get("task_id", "{script_id}")
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(ignore_https_errors=True, viewport={{"width": 1920, "height": 1080}})
        page = await context.new_page()
        await page.goto(target_url)
        runner = CaseRunner(page, assets, task_id)
        
        # Initialize driver for Lego blocks
        runner.driver.credentials = config.get("credentials", {{}})
        runner.driver.platform_config = config.get("platform_config", {{}})
"""
    for i, s in enumerate(steps):
        desc = s.get('description', s.get('thought', 'Step')).replace("'", "\\'")
        py_content += f"        with allure.step('{desc}'):\n"
        
        action = s.get('action') or s.get('action_name')
        params = s.get('params', {})
        
        if s.get('crop_image'):
            py_content += f"            success = runner.find_and_act('{s['crop_image']}', action='{action or 'click'}')\n"
            py_content += f"            if not success: pytest.fail('Failed to find visual target {s['crop_image']}')\n"
        elif action:
            service_parts = action.split('.')
            service_name = service_parts[0] if len(service_parts) > 1 else None
            method_name = service_parts[1] if len(service_parts) > 1 else action
            
            py_content += f"            print('Executing Lego Block: {action}')\n"
            py_content += f"            try:\n"
            schema_name = None
            if action in registry._actions:
                schema_cls = registry._actions[action]['schema']
                if schema_cls:
                    schema_name = schema_cls.__name__

            # Check if this is a database-defined code block
            db_block = db.query(MetaTestCase).filter(MetaTestCase.name == action).first() if db else None
            if db_block and db_block.steps_json and ("def " in db_block.steps_json or "import " in db_block.steps_json):
                py_content += f"            # Database-defined code block: {action}\n"
                # Indent the embedded code
                indented_code = "\n".join(["                " + line for line in db_block.steps_json.split("\n")])
                py_content += indented_code + "\n"
            elif service_name and service_name in ['fgt', 'web', 'fic']:
                if schema_name:
                    py_content += f"                res = await runner.{service_name}.{method_name}({schema_name}(**{params}))\n"
                else:
                    py_content += f"                res = await runner.{service_name}.{method_name}(**{params})\n"
                py_content += f"                if not res.success:\n"
                py_content += f"                    await attach_failure_screenshot(page, 'Failure after {action}')\n"
                py_content += f"                    pytest.fail(res.message)\n"
            else:
                py_content += f"                from app.engine.soar.registry import registry\n"
                py_content += f"                await registry.execute('{action}', runner.driver, **{params})\n"
            py_content += f"            except Exception as e:\n"
            py_content += f"                await attach_failure_screenshot(page, 'Exception during {action}')\n"
            py_content += f"                pytest.fail(f'Lego execution failed: {{e}}')\n"
        
        py_content += "            await page.wait_for_timeout(1000)\n"
            
    py_content += "\n        await browser.close()\n\nif __name__ == '__main__':\n    import pytest\n    pytest.main([__file__, '--alluredir=./allure-results'])"
    return py_content

def generate_case_script(case: ComposedTestCase, db: Session):
    """Generates an official Python script for a test case to enable Allure reporting."""
    script_id = case.id
    base_dir = SCRIPTS_DIR / f"group_{case.group_id}" / "shared"
    case_dir = base_dir / script_id
    base_dir.mkdir(parents=True, exist_ok=True)
    case_dir.mkdir(parents=True, exist_ok=True)

    try:
        steps = json.loads(case.steps_json)
        if not isinstance(steps, list):
            if isinstance(steps, dict) and "steps" in steps:
                steps = steps["steps"]
            else:
                steps = []
    except:
        steps = []

    # 1. Generate conftest.py with a 'config' fixture
    conftest_content = f"""import pytest
import json
import os

@pytest.fixture
def config():
    config_path = os.path.join(os.path.dirname(__file__), "{script_id}.json")
    if os.path.exists(config_path):
        with open(config_path, "r") as f:
            return json.load(f)
    return {{}}
"""
    (case_dir / "conftest.py").write_text(conftest_content, encoding="utf-8")

    # 2. Generate Python Script content
    py_content = generate_script_from_steps(case.name, case.url, script_id, steps, db)
    (case_dir / f"test_{script_id}.py").write_text(py_content, encoding="utf-8")
    
    # 3. Also save metadata/config in the case folder
    case_data = {
        "case_id": script_id,
        "goal": case.name or f"Test Case {{script_id}}",
        "url": case.url or "https://auto-core.qa.fortinet-us.com",
        "group_id": case.group_id,
        "plan": {"steps": steps},
        "credentials": {}, # Placeholder
        "created_at": datetime.utcnow().isoformat()
    }
    (case_dir / f"{script_id}.json").write_text(json.dumps(case_data, indent=2), encoding="utf-8")
    (base_dir / f"{script_id}.json").write_text(json.dumps(case_data, indent=2), encoding="utf-8")

@router.post("/test-cases/execute-case/{case_id}")
async def execute_case(
    case_id: str,
    url: Optional[str] = Body(None),
    credential_id: Optional[int] = Body(None),
    platform_config: Optional[str] = Body(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    case = db.query(ComposedTestCase).filter(ComposedTestCase.id == case_id).first()
    if not case:
        raise HTTPException(status_code=404, detail="Test case not found")
    if case.is_disabled:
        raise HTTPException(status_code=400, detail="Test case is disabled")
    user_group_ids = [g.id for g in current_user.groups]
    if current_user.role != "admin" and case.group_id not in user_group_ids:
        raise HTTPException(status_code=403, detail="You do not have permission to execute this test case.")

    run_id = f"run_{uuid.uuid4().hex[:8]}"

    # Check and lock mobile resource for the actual execution window.
    final_platform_config = platform_config or case.platform_config

    if case.platform != "web" and final_platform_config:
        try:
            config_data = json.loads(final_platform_config)
            device_id = config_data.get("device_id")
            if device_id:
                await _ensure_mobile_resource_available(device_id)
        except HTTPException: raise
        except Exception as e:
            logger.error(f"Failed to lock mobile resource: {e}")

    # Ensure script exists
    generate_case_script(case, db)

    # Use provided values or defaults from case
    final_url = url or case.url

    new_run = TestCaseRun(
        id=run_id,
        case_id=case.id,
        url=final_url,
        status="running",
        creator_id=current_user.id,
        group_id=case.group_id,
        credential_id=credential_id,
        platform_config=final_platform_config,
        started_at=datetime.utcnow()
    )
    db.add(new_run); db.commit()

    from app.engine.worker import execute_test_case_task
    execute_test_case_task.delay(run_id)

    return {"status": "dispatched", "run_id": run_id}
@router.get("/test-runs")
async def list_test_runs(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    query = db.query(TestCaseRun)
    if current_user.role != "admin":
        group_ids = [g.id for g in current_user.groups]
        query = query.filter(TestCaseRun.group_id.in_(group_ids))
    
    runs = query.order_by(TestCaseRun.created_at.desc()).all()
    return [{
        "id": r.id,
        "case_id": r.case_id,
        "case_name": r.case.name if r.case else "Deleted Case",
        "url": r.url,
        "status": r.status,
        "group": r.group.name if r.group else "Global",
        "creator": r.creator.username if r.creator else "System",
        "created_at": r.created_at.isoformat(),
        "started_at": r.started_at.isoformat() if r.started_at else None,
        "finished_at": r.finished_at.isoformat() if r.finished_at else None,
        "failure_reason": r.failure_reason,
        "report_url": r.report_url
    } for r in runs]

@router.get("/test-runs/{run_id}")
async def get_test_run_detail(run_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    run = db.query(TestCaseRun).filter(TestCaseRun.id == run_id).first()
    if not run: raise HTTPException(status_code=404)
    user_group_ids = [g.id for g in current_user.groups]
    if current_user.role != "admin" and run.group_id not in user_group_ids:
        raise HTTPException(status_code=403, detail="Not authorized for this test run")
    return {
        "id": run.id,
        "case_name": run.case.name if run.case else "Deleted Case",
        "url": run.url,
        "status": run.status,
        "failure_reason": run.failure_reason,
        "report_url": run.report_url,
        "started_at": run.started_at.isoformat() if run.started_at else None,
        "finished_at": run.finished_at.isoformat() if run.finished_at else None
    }

@router.delete("/test-runs/{run_id}")
async def delete_test_run(run_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    run = db.query(TestCaseRun).filter(TestCaseRun.id == run_id).first()
    if not run: raise HTTPException(status_code=404, detail="Test run not found")
    if run.creator_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to delete this test run")
    if run.status in ["pending", "running"]:
        raise HTTPException(status_code=409, detail="Cannot delete a test run while it is active")

    db.delete(run)
    db.commit()

    run_dir = REPORTS_DIR / run_id
    if run_dir.exists() and run_dir.is_dir():
        shutil.rmtree(run_dir)

    redis_client.delete(f"test_run:{run_id}:latest")
    return {"status": "success"}

@router.get("/history/stats")
async def get_history_stats(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    from sqlalchemy import func
    from datetime import timedelta
    
    # Base query for AI Mission tasks (not tied to a case)
    if current_user.role == "admin":
        base_query = db.query(Task).filter(Task.case_id == None)
    else:
        group_ids = [g.id for g in current_user.groups]
        base_query = db.query(Task).filter(
            Task.case_id == None,
            or_(
                Task.creator_id == current_user.id,
                (Task.is_public == True) & (Task.group_id.in_(group_ids))
            )
        )

    # 1. Status Counts
    stats_query = db.query(Task.status, func.count(Task.id)).filter(Task.case_id == None)
    if current_user.role != "admin":
        group_ids = [g.id for g in current_user.groups]
        stats_query = stats_query.filter(
            or_(
                Task.creator_id == current_user.id,
                (Task.is_public == True) & (Task.group_id.in_(group_ids))
            )
        )
    
    stats = stats_query.group_by(Task.status).all()
    status_counts = {s: count for s, count in stats}
    total_runs = sum(status_counts.values())
    
    # 2. Success Rate (Completed + Achieved) / Total
    success_count = status_counts.get("completed", 0) + status_counts.get("achieved", 0)
    success_rate = (success_count / total_runs * 100) if total_runs > 0 else 0

    # 3. Average Duration for completed tasks
    # SQLite doesn't have a direct way to calculate duration in SQL easily with datetime strings,
    # so we do it in Python for the last 100 tasks.
    recent_completed = base_query.filter(Task.status.in_(["completed", "achieved"]), Task.finished_at != None, Task.started_at != None).order_by(Task.finished_at.desc()).limit(100).all()
    
    durations = []
    for t in recent_completed:
        if t.finished_at and t.started_at:
            durations.append((t.finished_at - t.started_at).total_seconds())
    
    avg_duration = sum(durations) / len(durations) if durations else 0

    # 4. Recent Trend (last 7 days)
    seven_days_ago = datetime.utcnow() - timedelta(days=7)
    trend_stats = base_query.filter(Task.created_at >= seven_days_ago).all()
    
    return {
        "total_runs": total_runs,
        "success_rate": round(success_rate, 1),
        "avg_duration": round(avg_duration, 1),
        "status_distribution": status_counts,
        "failed_count": status_counts.get("failed", 0)
    }

@router.get("/health/ai-server")
async def check_ai_server():
    from app.core.config import AI_CHAT_MODEL, client

    models_url = str(client.base_url).rstrip("/") + "/models"
    headers = {"Authorization": f"Bearer {client.api_key}"}
    try:
        async with httpx.AsyncClient(timeout=5.0) as c:
            start_time = datetime.now()
            resp = await c.get(models_url, headers=headers)
            duration = (datetime.now() - start_time).total_seconds()

            if resp.status_code != 200:
                return {
                    "status": "disconnected",
                    "code": resp.status_code,
                    "msg": "Auth or API Error",
                }

            try:
                payload = resp.json()
            except ValueError:
                return {
                    "status": "disconnected",
                    "code": resp.status_code,
                    "msg": "Invalid /models response",
                }

            if isinstance(payload, list):
                model_entries = payload
            elif isinstance(payload, dict):
                model_entries = payload.get("data") or payload.get("models") or []
            else:
                model_entries = []
            available_models = {
                entry
                if isinstance(entry, str)
                else entry.get("id") or entry.get("name") or entry.get("model")
                for entry in model_entries
                if isinstance(entry, (dict, str))
            }

            if AI_CHAT_MODEL not in available_models:
                return {
                    "status": "disconnected",
                    "code": 400,
                    "msg": f"Configured model '{AI_CHAT_MODEL}' is not available",
                    "model": AI_CHAT_MODEL,
                }

            if duration > 2.0:
                return {"status": "unstable", "latency": duration, "model": AI_CHAT_MODEL}
            return {"status": "connected", "latency": duration, "model": AI_CHAT_MODEL}
    except Exception as e:
        return {"status": "disconnected", "error": str(e)}

# --- Data Endpoints (RESTORED) ---

@router.get("/get_materials")
async def get_materials_api(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    await sync_library()
    materials = []
    target_groups = db.query(Group).all() if current_user.role == "admin" else current_user.groups
    for group in target_groups:
        path = LIB_DIR / f"group_{group.id}"
        for scope in ["shared", "private"]:
            d = path / scope
            if scope == "private": d = d / current_user.username
            if not d.exists(): continue
            for f in d.rglob("*.png"):
                mf = f.with_suffix(".json")
                if mf.exists():
                    m = json.loads(mf.read_text())
                    rel_path = f.relative_to(LIB_DIR)
                    materials.append({
                        "name": m["name"], 
                        "group": group.name, 
                        "group_id": group.id,
                        "url": f"/library/{rel_path}",
                        "rel_path": str(rel_path)
                    })
    return {"materials": materials}

@router.delete("/materials")
async def delete_material(rel_path: str = Body(..., embed=True), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    path = LIB_DIR / rel_path
    if not path.exists() or not str(path).startswith(str(LIB_DIR)):
        raise HTTPException(status_code=404, detail="Material not found")
    
    # Check permissions
    # rel_path format: group_{id}/{scope}/...
    parts = rel_path.split('/')
    try:
        group_id = int(parts[0].replace("group_", ""))
        scope = parts[1]
    except:
        raise HTTPException(status_code=400, detail="Invalid path format")

    if current_user.role != "admin":
        user_group_ids = [g.id for g in current_user.groups]
        if group_id not in user_group_ids:
            raise HTTPException(status_code=403, detail="Not authorized for this group")
        if scope == "private" and current_user.username not in parts:
             raise HTTPException(status_code=403, detail="Not authorized to delete this private asset")

    # Delete png and json
    json_path = path.with_suffix(".json")
    if path.exists(): os.remove(path)
    if json_path.exists(): os.remove(json_path)
    
    return {"status": "success"}

@router.post("/sync_library")
async def trigger_sync_library(background_tasks: BackgroundTasks, current_user: User = Depends(get_current_user)):
    check_admin(current_user)
    background_tasks.add_task(sync_library)
    return {"status": "sync_started"}

@router.post("/knowledge/query")
async def query_knowledge(query: str = Body(..., embed=True), current_user: User = Depends(get_current_user)):
    session_id = f"kb_{uuid.uuid4().hex[:8]}"
    # Offload to Worker
    from app.engine.worker import query_knowledge_task
    query_knowledge_task.delay(query, session_id)
    return {"session_id": session_id}

@router.get("/knowledge/result/{session_id}")
async def get_knowledge_result(session_id: str):
    data = redis_client.get(f"kb:session:{session_id}")
    if not data:
        return {"status": "processing"}
    return json.loads(data)
@router.get("/get_knowledge")
async def get_knowledge_api(current_user: User = Depends(get_current_user)):
    files = []
    if KNOWLEDGE_DIR.exists():
        for f in KNOWLEDGE_DIR.glob("*.md"):
            files.append({"name": f.name, "size": f.stat().st_size, "modified": datetime.fromtimestamp(f.stat().st_mtime).isoformat()})
    return {"knowledge": sorted(files, key=lambda x: x['modified'], reverse=True)}

@router.get("/get_scripts")
async def get_scripts(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    target_groups = db.query(Group).all() if current_user.role == "admin" else current_user.groups
    scripts = []
    for group in target_groups:
        path = SCRIPTS_DIR / f"group_{group.id}"
        for scope in ["shared", "private"]:
            d = path / scope
            if scope == "private": d = d / current_user.username
            if not d.exists(): continue
            for f in d.glob("*.json"):
                if "_history" in f.name: continue
                try:
                    data = json.loads(f.read_text())
                    data["group_name"] = group.name
                    data["group_id"] = group.id
                    data["scope"] = scope
                    scripts.append(data)
                except: pass
    return {"scripts": sorted(scripts, key=lambda x: x.get('created_at', ''), reverse=True)}

@router.get("/read_knowledge/{name}")
async def read_knowledge(name: str, current_user: User = Depends(get_current_user)):
    path = KNOWLEDGE_DIR / name
    if not path.exists(): raise HTTPException(status_code=404)
    return {"content": path.read_text(encoding="utf-8")}

@router.post("/scripts/{script_id}/run")
async def run_script_background(script_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # 1. Check if script exists
    found = False
    for group_dir in SCRIPTS_DIR.glob("group_*"):
        for scope in ["shared", "private"]:
            d = group_dir / scope
            if scope == "private": d = d / current_user.username
            if (d / f"{script_id}.py").exists():
                found = True
                break
        if found: break
    
    if not found: raise HTTPException(status_code=404, detail="Script not found")
    
    # 2. Create Run Record
    new_run = ScriptRun(script_id=script_id, user_id=current_user.id)
    db.add(new_run)
    db.commit()
    db.refresh(new_run)
    
    # 3. Dispatch to Celery
    from app.engine.worker import execute_direct_script_task
    execute_direct_script_task.delay(script_id, new_run.id)
    
    return {"status": "dispatched", "run_id": new_run.id}

@router.get("/scripts/{script_id}")
async def get_script_details(script_id: str, current_user: User = Depends(get_current_user)):
    # 1. Find the script path
    script_path = None
    json_path = None
    
    for group_dir in SCRIPTS_DIR.glob("group_*"):
        for scope in ["shared", "private"]:
            d = group_dir / scope
            if scope == "private": d = d / current_user.username
            
            py_f = d / f"{script_id}.py"
            json_f = d / f"{script_id}.json"
            
            if py_f.exists():
                script_path = py_f
                json_path = json_f
                break
        if script_path: break
        
    if not script_path:
        raise HTTPException(status_code=404, detail="Script not found")

    # 2. Read content
    try:
        code = script_path.read_text(encoding="utf-8")
        metadata = {}
        if json_path and json_path.exists():
            metadata = json.loads(json_path.read_text(encoding="utf-8"))
        
        return {
            "script_id": script_id,
            "code": code,
            "metadata": metadata
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/scripts/{script_id}/runs")
async def list_script_runs(script_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    runs = db.query(ScriptRun).filter(ScriptRun.script_id == script_id).order_by(ScriptRun.created_at.desc()).all()
    return [{
        "id": r.id,
        "status": r.status,
        "created_at": r.created_at.isoformat(),
        "finished_at": r.finished_at.isoformat() if r.finished_at else None,
        "user": r.user.username
    } for r in runs]

@router.get("/scripts/runs/{run_id}")
async def get_run_details(run_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    run = db.query(ScriptRun).get(run_id)
    if not run: raise HTTPException(status_code=404)
    return {
        "id": run.id,
        "status": run.status,
        "logs": run.logs,
        "report_url": run.report_url,
        "script_name": run.script_name,
        "created_at": run.created_at.isoformat(),
        "finished_at": run.finished_at.isoformat() if run.finished_at else None
    }

@router.delete("/scripts/runs/{run_id}")
async def delete_run_record(run_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    run = db.query(ScriptRun).get(run_id)
    if not run: raise HTTPException(status_code=404)
    db.delete(run); db.commit()
    return {"status": "success"}

# --- WebSocket Observer ---
@router.websocket("/ws/scripts/runs/{run_id}/stream")
async def run_script_stream_websocket(websocket: WebSocket, run_id: int):
    await websocket.accept()
    pubsub = redis_client.pubsub()
    pubsub.subscribe(f"script_run:{run_id}:stream")
    try:
        while True:
            msg = pubsub.get_message(ignore_subscribe_messages=True)
            if msg:
                await websocket.send_text(msg['data'].decode('utf-8'))
            await asyncio.sleep(0.1)
    except: pass
    finally:
        await websocket.close()

@router.websocket("/ws/scripts/{script_id}/run")
async def run_script_websocket(websocket: WebSocket, script_id: str):
    await websocket.accept()
    
    # 1. Find the script path
    script_path = None
    group_id = None
    scope_path = None
    
    for group_dir in SCRIPTS_DIR.glob("group_*"):
        for scope in ["shared", "private"]:
            d = group_dir / scope
            f = d / f"{script_id}.py"
            if f.exists():
                script_path = f
                group_id = group_dir.name.split('_')[1]
                scope_path = scope
                break
        if script_path: break
        
    if not script_path:
        await websocket.send_text("Error: Script not found")
        await websocket.close()
        return

    # 2. Prepare container
    exec_id = f"run_{script_id}_{uuid.uuid4().hex[:4]}"
    try:
        DockerManager.start_container(exec_id)
        
        # 3. Copy scripts to container (Workaround for volume mounting issues in DooD)
        # We also copy any .json file and sub-assets if they exist
        rel_dir = f"scripts/group_{group_id}/{scope_path}"
        container_script_path = f"/app/{rel_dir}/{script_id}.py"
        container_json_path = f"/app/{rel_dir}/{script_id}.json"
        
        DockerManager.put_file_to_container(exec_id, script_path, container_script_path)
        
        json_path = script_path.with_suffix(".json")
        if json_path.exists():
            DockerManager.put_file_to_container(exec_id, json_path, container_json_path)
            
        # If there is a directory with the same name (assets), copy it too
        assets_dir = script_path.parent / script_id
        if assets_dir.exists() and assets_dir.is_dir():
            DockerManager.put_directory_to_container(exec_id, assets_dir, f"/app/{rel_dir}")
        
        # 4. Execute and Stream
        cmd = f"bash -c 'cd /app/{rel_dir} && python3 {script_id}.py'"
        
        await websocket.send_text(f"--- Starting Direct Execution: {script_id} ---")
        output_gen = DockerManager.run_command_stream(exec_id, cmd)
        
        for chunk in output_gen:
            if chunk:
                await websocket.send_text(chunk.decode('utf-8', errors='ignore'))
                
        await websocket.send_text("--- Execution Finished ---")
    except Exception as e:
        await websocket.send_text(f"--- Execution Error: {str(e)} ---")
    finally:
        DockerManager.stop_container(exec_id)
        await websocket.close()

@router.websocket("/ws/task/{task_id}")
async def task_websocket(websocket: WebSocket, task_id: str, token: str):
    await websocket.accept()
    pubsub = redis_client.pubsub()
    pubsub.subscribe(f"task:{task_id}:stream")

    # Set initial heartbeat when WebSocket connects
    db = SessionLocal()
    task = db.query(Task).filter(Task.id == task_id).first()
    if task and task.status == "running":
        task.heartbeat_at = datetime.utcnow()
        db.commit()
    db.close()

    try:
        latest = redis_client.get(f"task:{task_id}:latest")
        if latest: await websocket.send_text(latest)
        while True:
            msg = pubsub.get_message(ignore_subscribe_messages=True)
            if msg:
                data = json.loads(msg['data'])
                await websocket.send_text(msg['data'])

                # Update heartbeat on running status updates
                if data.get("status") == "running":
                    db = SessionLocal()
                    task = db.query(Task).filter(Task.id == task_id).first()
                    if task:
                        task.heartbeat_at = datetime.utcnow()
                        db.commit()
                    db.close()

                if data.get("status") in ["completed", "achieved", "failed"]:
                    break
            await asyncio.sleep(0.1)
    except: pass
    finally:
        pubsub.unsubscribe()
        await websocket.close()

# --- Admin Routes ---
@router.get("/admin/users")
async def admin_get_users(page: int = 1, page_size: int = 8, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role != "admin":
        return {"total": 1, "items": [{"id": current_user.id, "username": current_user.username, "role": current_user.role, "groups": [{"id": g.id, "name": g.name} for g in current_user.groups]}]}
    
    total = db.query(User).count()
    users = db.query(User).offset((page - 1) * page_size).limit(page_size).all()
    
    return {
        "total": total,
        "items": [{"id": u.id, "username": u.username, "role": u.role, "groups": [{"id": g.id, "name": g.name} for g in u.groups]} for u in users]
    }

@router.get("/admin/groups/detail")
async def admin_get_groups_detail(page: int = 1, page_size: int = 8, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin(current_user)
    total = db.query(Group).count()
    groups = db.query(Group).offset((page - 1) * page_size).limit(page_size).all()
    return {
        "total": total,
        "items": [{"id": g.id, "name": g.name, "users": [{"id": u.id, "username": u.username} for u in g.users]} for g in groups]
    }

@router.post("/admin/groups")
async def admin_create_group(name: str = Body(..., embed=True), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin(current_user)
    db.add(Group(name=name)); db.commit(); return {"status": "success"}

@router.delete("/admin/groups/{group_id}")
async def admin_delete_group(group_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin(current_user); g = db.query(Group).get(group_id)
    if g and g.name != "Global": db.delete(g); db.commit()
    return {"status": "success"}

@router.get("/admin/tools")
async def admin_list_tools(page: int = 1, page_size: int = 8, current_user: User = Depends(get_current_user)):
    check_admin(current_user)
    # Mocking tool list based on existing tool files
    all_tools = [
        {"name": "agent_browser", "description": "Core automation tool using Playwright/Docker", "status": "active"},
        {"name": "otp_fetcher", "description": "IMAP-based verification code retrieval", "status": "active"},
        {"name": "rag_query", "description": "LlamaIndex hybrid search integration", "status": "active"},
        {"name": "deploy_to_vercel", "description": "Automated frontend deployment utility", "status": "experimental"}
    ]
    total = len(all_tools)
    items = all_tools[(page - 1) * page_size : page * page_size]
    return {"total": total, "items": items}

@router.post("/admin/groups/{group_id}/users/{user_id}")
async def admin_add_to_group(group_id: int, user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role != "admin" and current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this user")
    u, g = db.query(User).get(user_id), db.query(Group).get(group_id)
    if u and g and g not in u.groups: u.groups.append(g); db.commit()
    return {"status": "success"}

@router.delete("/admin/groups/{group_id}/users/{user_id}")
async def admin_remove_from_group(group_id: int, user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role != "admin" and current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this user")
    u, g = db.query(User).get(user_id), db.query(Group).get(group_id)
    if u and g in u.groups: u.groups.remove(g); db.commit()
    return {"status": "success"}

@router.delete("/admin/users/{user_id}")
async def admin_delete_user(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin(current_user)
    u = db.query(User).get(user_id)
    if not u: raise HTTPException(status_code=404, detail="User not found")
    if u.id == current_user.id: raise HTTPException(status_code=400, detail="Cannot delete yourself")
    db.delete(u); db.commit()
    return {"status": "success"}

@router.put("/admin/users/{user_id}/role")
async def admin_update_role(user_id: int, role: str = Body(...), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin(current_user)
    u = db.query(User).get(user_id)
    if not u: raise HTTPException(status_code=404, detail="User not found")
    
    if role == "admin":
        # Clear all existing groups
        u.groups = []
        # Find and add to Global group
        global_group = db.query(Group).filter(Group.name == "Global").first()
        if global_group:
            u.groups.append(global_group)
            
    u.role = role
    db.commit()
    return {"status": "success"}

@router.post("/user/change-password")
async def change_password(old_p: str = Body(...), new_p: str = Body(...), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if not verify_password(old_p, current_user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect old password")
    current_user.hashed_password = get_password_hash(new_p)
    db.commit()
    return {"status": "success"}

@router.get("/user/profile")
async def get_my_profile(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "username": current_user.username,
        "role": current_user.role,
        "onboarding_dismissed": current_user.onboarding_dismissed or False,
        "groups": [{"id": g.id, "name": g.name} for g in current_user.groups]
    }

@router.post("/user/onboarding/dismiss")
async def dismiss_onboarding(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Mark onboarding as dismissed for the current user"""
    current_user.onboarding_dismissed = True
    db.commit()
    return {"status": "success", "onboarding_dismissed": True}

@router.get("/user/onboarding/status")
async def get_onboarding_status(current_user: User = Depends(get_current_user)):
    """Get onboarding status for the current user"""
    return {"onboarding_dismissed": current_user.onboarding_dismissed or False}

# --- ConfigMaps (Group Assets) ---
@router.get("/config-maps")
async def list_config_maps(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role == "admin":
        maps = db.query(ConfigMap).all()
    else:
        group_ids = [g.id for g in current_user.groups]
        maps = db.query(ConfigMap).filter(ConfigMap.group_id.in_(group_ids)).all()
    return [{
        "id": m.id,
        "name": m.name,
        "filename": m.filename,
        "group_name": m.group.name,
        "group_id": m.group_id,
        "created_at": m.created_at.isoformat()
    } for m in maps]

@router.post("/config-maps")
async def upload_config_map(
    name: str = Form(...),
    group_id: int = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Authorization: Ensure user belongs to group OR is admin
    if current_user.role != "admin" and group_id not in [g.id for g in current_user.groups]:
        raise HTTPException(status_code=403, detail="You do not have permission to upload to this group.")
    
    content = await file.read()
    new_map = ConfigMap(
        name=name,
        filename=file.filename,
        content_type=file.content_type,
        data=content,
        group_id=group_id
    )
    db.add(new_map)
    db.commit()
    return {"status": "success", "id": new_map.id}

@router.delete("/config-maps/{map_id}")
async def delete_config_map(map_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    m = db.query(ConfigMap).get(map_id)
    if not m: raise HTTPException(status_code=404)
    
    if current_user.role != "admin" and m.group_id not in [g.id for g in current_user.groups]:
        raise HTTPException(status_code=403, detail="Not authorized to delete this asset")
        
    db.delete(m)
    db.commit()
    return {"status": "success"}

@router.get("/config-maps/{map_id}/content")
async def get_config_map_content(map_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    m = db.query(ConfigMap).get(map_id)
    if not m: raise HTTPException(status_code=404)
    
    # Authorization check
    if current_user.role != "admin" and m.group_id not in [g.id for g in current_user.groups]:
        raise HTTPException(status_code=403, detail="Not authorized")
        
    return Response(content=m.data, media_type=m.content_type)

# --- Credentials Vault (Group Asset) ---
@router.get("/credentials")
async def list_credentials(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role == "admin":
        creds = db.query(Credential).all()
    else:
        group_ids = [g.id for g in current_user.groups]
        creds = db.query(Credential).filter(Credential.group_id.in_(group_ids)).all()
    return [{
        "id": c.id, "name": c.name, "username": c.username, "password": c.password, 
        "email_user": c.email_user, "email_pass": c.email_pass,
        "pop3_server": c.pop3_server or "pop.gmail.com",
        "group": c.group.name, "group_id": c.group_id
    } for c in creds]

def _normalize_optional_secret(value: Optional[str]) -> Optional[str]:
    if value is None:
        return None
    value = value.strip()
    return value or None

def _validate_credential_pairs(u: Optional[str], p: Optional[str], email_u: Optional[str], email_p: Optional[str]) -> None:
    has_product = bool(u) or bool(p)
    has_email = bool(email_u) or bool(email_p)
    if has_product and not (u and p):
        raise HTTPException(status_code=400, detail="Product username and password must be provided together")
    if has_email and not (email_u and email_p):
        raise HTTPException(status_code=400, detail="OTP email and password must be provided together")
    if not has_product and not has_email:
        raise HTTPException(status_code=400, detail="Provide product credentials, OTP email credentials, or both")

@router.post("/credentials")
async def create_credential(name: str = Body(...), u: Optional[str] = Body(None), p: Optional[str] = Body(None), email_u: Optional[str] = Body(None), email_p: Optional[str] = Body(None), pop3_server: Optional[str] = Body("pop.gmail.com"), group_id: int = Body(...), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Verify user belongs to group or is admin
    if current_user.role != "admin" and group_id not in [g.id for g in current_user.groups]:
        raise HTTPException(status_code=403, detail="Not a member of this group")

    u = _normalize_optional_secret(u)
    p = _normalize_optional_secret(p)
    email_u = _normalize_optional_secret(email_u)
    email_p = _normalize_optional_secret(email_p)
    pop3_server = _normalize_optional_secret(pop3_server) or "pop.gmail.com"
    _validate_credential_pairs(u, p, email_u, email_p)

    new_cred = Credential(name=name, username=u, password=p, email_user=email_u, email_pass=email_p, pop3_server=pop3_server, group_id=group_id)
    db.add(new_cred); db.commit()
    return {"status": "success"}

@router.put("/credentials/{cred_id}")
async def update_credential(cred_id: int, name: str = Body(...), u: Optional[str] = Body(None), p: Optional[str] = Body(None), email_u: Optional[str] = Body(None), email_p: Optional[str] = Body(None), pop3_server: Optional[str] = Body("pop.gmail.com"), group_id: int = Body(...), clear_product: bool = Body(False), clear_email: bool = Body(False), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """Update an existing credential. Password fields can be cleared explicitly."""
    cred = db.query(Credential).get(cred_id)
    if not cred:
        raise HTTPException(status_code=404, detail="Credential not found")

    # Verify user has permission
    if current_user.role != "admin" and cred.group_id not in [g.id for g in current_user.groups]:
        raise HTTPException(status_code=403, detail="Not authorized to update this credential")

    # Update fields
    u = _normalize_optional_secret(u)
    p = _normalize_optional_secret(p)
    email_u = _normalize_optional_secret(email_u)
    email_p = _normalize_optional_secret(email_p)
    pop3_server = _normalize_optional_secret(pop3_server) or "pop.gmail.com"

    final_u = None if clear_product else u
    final_p = None if clear_product else (p if p is not None else cred.password)
    final_email_u = None if clear_email else email_u
    final_email_p = None if clear_email else (email_p if email_p is not None else cred.email_pass)
    _validate_credential_pairs(final_u, final_p, final_email_u, final_email_p)

    cred.name = name
    cred.username = final_u
    cred.password = final_p
    cred.email_user = final_email_u
    cred.email_pass = final_email_p
    cred.pop3_server = pop3_server
    cred.group_id = group_id
    db.commit()
    return {"status": "success"}

@router.delete("/credentials/{cred_id}")
async def delete_credential(cred_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    cred = db.query(Credential).get(cred_id)
    if not cred: return {"status": "success"}

    if current_user.role != "admin" and cred.group_id not in [g.id for g in current_user.groups]:
        raise HTTPException(status_code=403, detail="Not authorized to delete this group asset")

    db.delete(cred); db.commit()
    return {"status": "success"}

class PasswordResetRequest(BaseModel):
    new_p: str

@router.post("/admin/users/{user_id}/reset-password")
async def admin_reset_password(user_id: int, req: PasswordResetRequest, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin(current_user)
    u = db.query(User).get(user_id)
    if not u: raise HTTPException(status_code=404, detail="User not found")
    u.hashed_password = get_password_hash(req.new_p)
    db.commit()
    return {"status": "success"}

@router.get("/admin/groups/{group_id}/assets")
async def admin_group_assets(group_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin(current_user)
    mats, scrs = [], []
    lp = LIB_DIR / f"group_{group_id}"
    for sc in ["shared", "private"]:
        sd = lp / sc
        if sd.exists():
            for f in sd.rglob("*.png"):
                mf = f.with_suffix(".json")
                if mf.exists(): m = json.loads(mf.read_text()); mats.append({"name": m["name"], "scope": sc, "url": f"/library/group_{group_id}/{sc}/{f.name}"})
    return {"materials": mats, "scripts": scrs} # Simplified

# --- Mobile Apps (Pre-defined) ---
@router.get("/mobile/apps")
async def list_mobile_apps(page: int = 1, page_size: int = 8, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    from app.core.database import MobileApp
    total = db.query(MobileApp).count()
    apps = db.query(MobileApp).offset((page - 1) * page_size).limit(page_size).all()
    return {
        "total": total,
        "items": [{
            "id": a.id, "name": a.name, "package_id": a.package_id, "platform": a.platform
        } for a in apps]
    }

@router.post("/mobile/apps")
async def upsert_mobile_app(
    id: Optional[int] = Body(None),
    name: str = Body(...), 
    package_id: str = Body(...), 
    platform: str = Body(...), 
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
):
    check_admin(current_user)
    from app.core.database import MobileApp
    if id:
        app = db.query(MobileApp).get(id)
        if not app: raise HTTPException(status_code=404, detail="App not found")
        app.name = name
        app.package_id = package_id
        app.platform = platform
    else:
        app = MobileApp(name=name, package_id=package_id, platform=platform)
        db.add(app)
    db.commit()
    return {"status": "success"}

@router.delete("/mobile/apps/{app_id}")
async def delete_mobile_app(app_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin(current_user)
    from app.core.database import MobileApp
    app = db.query(MobileApp).get(app_id)
    if app:
        db.delete(app); db.commit()
    return {"status": "success"}

@router.get("/admin/logs")
async def get_admin_logs(
    q: Optional[str] = None,
    level: Optional[str] = None,
    task_id: Optional[str] = None,
    page: int = 1,
    page_size: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin only")

    # If no search query is provided, return empty as per requirement
    if not q and not task_id:
        return {"items": [], "total": 0}

    from sqlalchemy import or_, func
    from app.core.database import AuditLog, Task, TestCaseRun

    # Filter only for logs with a task_id (Missions and Runs)
    query = db.query(AuditLog).filter(AuditLog.task_id.isnot(None))

    if q:
        # User requested to search by ID specifically OR keyword in message
        query = query.filter(or_(
            AuditLog.task_id == q,
            AuditLog.task_id.contains(q),
            AuditLog.message.contains(q)
        ))

    if task_id:
        query = query.filter(AuditLog.task_id == task_id)

    if level:
        query = query.filter(AuditLog.level == level)

    total = query.count()
    logs = query.order_by(AuditLog.created_at.desc()).offset((page - 1) * page_size).limit(page_size).all()

    # Post-process to add mission/case context
    results = []
    for l in logs:
        context = "Mission" if l.task_id.startswith("task_") else "Run"
        # Fetch detailed context if possible
        if l.task_id.startswith("task_"):
            t = db.query(Task).filter(Task.id == l.task_id).first()
            if t: context = f"Mission: {t.goal[:40]}..."
        elif l.task_id.startswith("run_"):
            r = db.query(TestCaseRun).filter(TestCaseRun.id == l.task_id).first()
            if r and r.case: context = f"Run: {r.case.name}"

        results.append({
            "id": l.id,
            "task_id": l.task_id,
            "level": l.level,
            "module": l.module,
            "message": l.message,
            "context": context,
            "created_at": l.created_at.isoformat()
        })

    return {"items": results, "total": total}
