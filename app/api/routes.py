import json
import uuid
import asyncio
import shutil
import base64
from datetime import datetime
from typing import Optional, List
from pathlib import Path
from fastapi import APIRouter, WebSocket, Body, WebSocketDisconnect, Depends, HTTPException, status, BackgroundTasks
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import jwt
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.engine.agent import StreamingSupervisor
from app.engine.agent.planner import Planner
from app.engine.worker import execute_automation_task
from app.engine.library import sync_library
from app.core.config import SCRIPTS_DIR, LIB_DIR, KNOWLEDGE_DIR, REPORTS_DIR, SECRET_KEY, ALGORITHM, redis_client
from app.core.auth import verify_password, get_password_hash, create_access_token, get_user
from app.core.database import get_db, User, Group, Task

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

active_tasks = {}

# --- Auth Dependencies ---
async def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        u = get_user(db, payload.get("sub"))
        if not u: raise HTTPException(status_code=401)
        return u
    except: raise HTTPException(status_code=401)

def check_admin(user: User):
    if user.role != "admin": raise HTTPException(status_code=403)

# --- Auth & Groups ---
@router.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400)
    return {"access_token": create_access_token(data={"sub": user.username}), "token_type": "bearer", "role": user.role}

@router.get("/groups/list")
async def list_groups(db: Session = Depends(get_db)):
    return [{"id": g.id, "name": g.name} for g in db.query(Group).all()]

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

@router.post("/tasks")
async def create_task(url: str = Body(...), goal: str = Body(...), group_id: int = Body(...), is_public: bool = Body(False), generation_mode: str = Body("fuzzy"), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # 1. Immediately create PENDING record
    task_id = f"task_{uuid.uuid4().hex[:8]}"
    new_task = Task(id=task_id, url=url, goal=goal, group_id=group_id, creator_id=current_user.id, status="planning", is_public=is_public, generation_mode=generation_mode)
    db.add(new_task); db.commit()
    
    # 2. Asynchronously send to MQ for AI plan generation
    from app.engine.worker import generate_planning_task
    generate_planning_task.delay(url, goal, task_id, generation_mode)
    
    return {"status": "planning_dispatched", "task_id": task_id}

@router.get("/tasks")
async def list_tasks(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role == "admin":
        tasks = db.query(Task).all()
    else:
        group_ids = [g.id for g in current_user.groups]
        # Users see tasks they created OR tasks that are public AND in their group
        tasks = db.query(Task).filter(
            or_(
                Task.creator_id == current_user.id,
                (Task.is_public == True) & (Task.group_id.in_(group_ids))
            )
        ).all()
    return [{"id": t.id, "goal": t.goal, "status": t.status, "creator": t.creator.username, "group": t.group.name, "is_mine": t.creator_id == current_user.id, "created_at": t.created_at.isoformat(), "is_public": t.is_public} for t in tasks]

@router.get("/tasks/{task_id}")
async def get_task_detail(task_id: str, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task: raise HTTPException(status_code=404)
    return {"id": task.id, "url": task.url, "goal": task.goal, "status": task.status, "plan": json.loads(task.plan) if task.plan else None, "is_public": task.is_public}

@router.post("/tasks/{task_id}/execute")
async def run_task(task_id: str, plan_data: dict = Body(...), db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task: raise HTTPException(status_code=404)
    task.status = "running"; task.plan = json.dumps(plan_data); db.commit()
    execute_automation_task.delay(task.url, task.goal, task.group_id, plan_data, task.id)
    return {"status": "dispatched"}

@router.get("/tasks/{task_id}/report")
async def get_task_report(task_id: str, current_user: User = Depends(get_current_user)):
    task_dir = REPORTS_DIR / task_id
    if not task_dir.exists():
        return {"history": []}
    
    history = []
    # We look for files matching step_{i}_pre.png and try to find matching metadata if we had any
    # For now, let's reconstruct based on the saved images in the folder
    images = sorted(list(task_dir.glob("step_*_pre.png")), key=lambda x: int(x.name.split('_')[1]))
    
    for img_path in images:
        step_num = img_path.name.split('_')[1]
        b64_data = base64.b64encode(img_path.read_bytes()).decode('utf-8')
        
        # Try to read matching decision JSON
        thought = "N/A"
        action = f"Step {int(step_num)+1}"
        json_path = task_dir / f"step_{step_num}_decision.json"
        if json_path.exists():
            try:
                data = json.loads(json_path.read_text(encoding="utf-8"))
                thought = data.get("thought", data.get("explanation", "N/A"))
                action = f"{data.get('action')} -> {data.get('element_name')}"
            except: pass

        history.append({
            "action": action,
            "desc": f"Visual state captured at step {step_num}",
            "thought": thought,
            "screenshot": b64_data,
            "timestamp": datetime.fromtimestamp(img_path.stat().st_mtime).strftime("%H:%M:%S")
        })
    
    return {"history": history}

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

import httpx

@router.post("/tasks/{task_id}/replan")
async def replan_task(task_id: str, generation_mode: Optional[str] = Body(None), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task: raise HTTPException(status_code=404)
    if task.creator_id != current_user.id and current_user.role != "admin": raise HTTPException(status_code=403)

    if generation_mode:
        task.generation_mode = generation_mode
    
    task.status = "planning"
    task.plan = None
    db.commit()

    from app.engine.worker import generate_planning_task
    generate_planning_task.delay(task.url, task.goal, task.id, task.generation_mode)
    return {"status": "replan_dispatched"}

@router.get("/health/ai-server")
async def check_ai_server():
    from app.core.config import client
    # Targeting the standard /models endpoint for a real "is the AI service up" check
    models_url = str(client.base_url).rstrip("/") + "/models"
    headers = {"Authorization": f"Bearer {client.api_key}"}
    try:
        async with httpx.AsyncClient(timeout=5.0) as c:
            start_time = datetime.now()
            resp = await c.get(models_url, headers=headers)
            duration = (datetime.now() - start_time).total_seconds()

            if resp.status_code == 200:
                if duration > 2.0: return {"status": "unstable", "latency": duration}
                return {"status": "connected", "latency": duration}
            else:
                return {"status": "disconnected", "code": resp.status_code, "msg": "Auth or API Error"}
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
                    materials.append({"name": m["name"], "group": group.name, "url": f"/library/group_{group.id}/{scope}/{f.name if scope=='shared' else current_user.username+'/'+f.name}"})
    return {"materials": materials}

@router.post("/sync_library")
async def trigger_sync_library(background_tasks: BackgroundTasks, current_user: User = Depends(get_current_user)):
    check_admin(current_user)
    background_tasks.add_task(sync_library)
    return {"status": "sync_started"}

from app.engine.rag_engine import RAGEngine

# Initialize RAG Engine globally
rag_engine = RAGEngine()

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
                    data["group"] = group.name; data["scope"] = scope
                    scripts.append(data)
                except: pass
    return {"scripts": sorted(scripts, key=lambda x: x.get('created_at', ''), reverse=True)}

@router.get("/read_knowledge/{name}")
async def read_knowledge(name: str, current_user: User = Depends(get_current_user)):
    path = KNOWLEDGE_DIR / name
    if not path.exists(): raise HTTPException(status_code=404)
    return {"content": path.read_text(encoding="utf-8")}

# --- WebSocket Observer ---
@router.websocket("/ws/task/{task_id}")
async def task_websocket(websocket: WebSocket, task_id: str, token: str):
    await websocket.accept()
    pubsub = redis_client.pubsub()
    pubsub.subscribe(f"task:{task_id}:stream")
    try:
        latest = redis_client.get(f"task:{task_id}:latest")
        if latest: await websocket.send_text(latest)
        while True:
            msg = pubsub.get_message(ignore_subscribe_messages=True)
            if msg:
                await websocket.send_text(msg['data'])
                if json.loads(msg['data']).get("status") in ["completed", "failed"]: break
            await asyncio.sleep(0.1)
    except: pass
    finally:
        pubsub.unsubscribe(); await websocket.close()

# --- Admin Routes ---
@router.get("/admin/users")
async def admin_get_users(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role == "admin":
        users = db.query(User).all()
    else:
        users = [current_user]
    return [{"id": u.id, "username": u.username, "role": u.role, "groups": [{"id": g.id, "name": g.name} for g in u.groups]} for u in users]

@router.get("/admin/groups/detail")
async def admin_get_groups_detail(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin(current_user)
    return [{"id": g.id, "name": g.name, "users": [{"id": u.id, "username": u.username} for u in g.users]} for g in db.query(Group).all()]

@router.post("/admin/groups")
async def admin_create_group(name: str = Body(...), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin(current_user)
    db.add(Group(name=name)); db.commit(); return {"status": "success"}

@router.delete("/admin/groups/{group_id}")
async def admin_delete_group(group_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin(current_user); g = db.query(Group).get(group_id)
    if g and g.name != "Global": db.delete(g); db.commit()
    return {"status": "success"}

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

@router.put("/admin/users/{user_id}/role")
async def admin_update_role(user_id: int, role: str = Body(...), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin(current_user); u = db.query(User).get(user_id)
    if u: u.role = role; db.commit()
    return {"status": "success"}

@router.post("/user/change-password")
async def change_password(old_p: str = Body(...), new_p: str = Body(...), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if not verify_password(old_p, current_user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect old password")
    current_user.hashed_password = get_password_hash(new_p)
    db.commit()
    return {"status": "success"}

@router.post("/admin/users/{user_id}/reset-password")
async def admin_reset_password(user_id: int, new_p: str = Body(...), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin(current_user)
    u = db.query(User).get(user_id)
    if not u: raise HTTPException(status_code=404, detail="User not found")
    u.hashed_password = get_password_hash(new_p)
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
