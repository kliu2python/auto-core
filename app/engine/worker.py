import asyncio
import json
import logging
import re
import shutil
import time
from datetime import datetime
from pathlib import Path
from typing import Optional

from app.core.celery_app import celery_app
from app.core.database import SessionLocal, Task, ComposedTestCase, ScriptRun, TestCaseRun, TaskExecutionState
from app.core.config import (
    redis_client, REPORTS_DIR, SCRIPTS_DIR
)
from app.engine.agent import StreamingSupervisor, Planner
from app.engine.docker_executor import DockerManager
from app.core.logging_config import task_id_var
from app.engine.reliability import (
    classify_failure,
    execution_state_to_summary,
    get_or_create_execution_state,
    status_for_failure_category,
)

logger = logging.getLogger("Worker")
logger.setLevel(logging.INFO)

def _execution_video_url(task_id: str) -> Optional[str]:
    """Return the report video URL for web or mobile recordings if present."""
    candidates = [
        REPORTS_DIR / task_id / filename
        for filename in ("execution.mp4", "recording.mp4", "execution.webm")
    ]
    existing = [path for path in candidates if path.exists()]
    if existing:
        newest = max(existing, key=lambda path: path.stat().st_mtime)
        return f"/reports/{task_id}/{newest.name}"
    return None

def _normalize_precise_script_for_async_playwright(source: str) -> str:
    """Upgrade older generated lego scripts away from sync Playwright loop nesting."""
    if (
        "from playwright.sync_api import sync_playwright" in source
        and "run_until_complete" in source
    ):
        source = source.replace(
            "from playwright.sync_api import sync_playwright",
            "from playwright.async_api import async_playwright",
        )
        source = source.replace(
            "def test_run_case(config):\n    # assets are in the same folder",
            "def test_run_case(config):\n"
            "    asyncio.run(_run_case(config))\n\n"
            "async def _run_case(config):\n"
            "    # assets are in the same folder",
        )
        source = source.replace("with sync_playwright() as p:", "async with async_playwright() as p:")
        source = source.replace("browser = p.chromium.launch(", "browser = await p.chromium.launch(")
        source = source.replace("page = browser.new_page(", "page = await browser.new_page(")
        source = source.replace("page.goto(", "await page.goto(")
        source = source.replace("page.wait_for_timeout(", "await page.wait_for_timeout(")
        source = source.replace("browser.close()", "await browser.close()")
        source = re.sub(r"^\s*loop = asyncio\.get_event_loop\(\)\n", "", source, flags=re.MULTILINE)
        source = re.sub(r"loop\.run_until_complete\((.+)\)", r"await \1", source)

    if "ignore_https_errors=True" not in source:
        source = re.sub(
            r"^(?P<indent>\s*)page = await browser\.new_page\(viewport=(?P<viewport>\{[^\n]+\})\)$",
            r"\g<indent>context = await browser.new_context(ignore_https_errors=True, viewport=\g<viewport>)\n\g<indent>page = await context.new_page()",
            source,
            flags=re.MULTILINE,
        )
        source = re.sub(
            r"^(?P<indent>\s*)page = browser\.new_page\(viewport=(?P<viewport>\{[^\n]+\})\)$",
            r"\g<indent>context = browser.new_context(ignore_https_errors=True, viewport=\g<viewport>)\n\g<indent>page = context.new_page()",
            source,
            flags=re.MULTILINE,
        )

    if "async def attach_failure_screenshot" not in source:
        source = source.replace(
            "\n@allure.title",
            "\nasync def attach_failure_screenshot(page, name=\"Failure screenshot\"):\n"
            "    try:\n"
            "        screenshot = await page.screenshot(full_page=True)\n"
            "        allure.attach(screenshot, name=name, attachment_type=allure.attachment_type.PNG)\n"
            "    except Exception as screenshot_error:\n"
            "        allure.attach(str(screenshot_error), name=\"Failure screenshot capture error\", attachment_type=allure.attachment_type.TEXT)\n\n"
            "@allure.title",
            1,
        )

    source = re.sub(
        r"(?P<indent>\s*)if not res\.success: pytest\.fail\(res\.message\)",
        r"\g<indent>if not res.success:\n\g<indent>    await attach_failure_screenshot(page, 'Failure after lego action')\n\g<indent>    pytest.fail(res.message)",
        source,
    )
    source = re.sub(
        r"(?P<indent>\s*)except Exception as e: pytest\.fail\(f'Lego execution failed: \{e\}'\)",
        r"\g<indent>except Exception as e:\n\g<indent>    await attach_failure_screenshot(page, 'Exception during lego action')\n\g<indent>    pytest.fail(f'Lego execution failed: {e}')",
        source,
    )
    return source

def _stage_test_script_for_run(script_path: Path, run_id: str) -> Path:
    """Copy the test case folder into the run report dir and patch stale generated code."""
    source_dir = script_path.parent
    staged_dir = REPORTS_DIR / run_id / "source"
    staged_dir.mkdir(parents=True, exist_ok=True)

    for item in source_dir.iterdir():
        target = staged_dir / item.name
        if item.is_dir():
            shutil.copytree(item, target, dirs_exist_ok=True)
        else:
            shutil.copy2(item, target)

    staged_script = staged_dir / script_path.name
    source = staged_script.read_text(encoding="utf-8")
    normalized = _normalize_precise_script_for_async_playwright(source)
    if normalized != source:
        staged_script.write_text(normalized, encoding="utf-8")
    return staged_script

@celery_app.task(name="generate_planning_task")
def generate_planning_task(url, goal, task_id, generation_mode="fuzzy", config_map_id=None):
    token = task_id_var.set(task_id)
    async def run_planning():
        try:
            db = SessionLocal()
            task = db.query(Task).filter(Task.id == task_id).first()
            credentials = None
            history = None
            group_id = task.group_id if task else None
            platform = task.platform if task else "web"
            platform_config = task.platform_config if task else None
            if task and task.credential:
                credentials = {
                    "u": task.credential.username,
                    "p": task.credential.password,
                    "eu": task.credential.email_user,
                    "ep": task.credential.email_pass,
                    "pop3": task.credential.pop3_server or "pop.gmail.com",
                }
            
            from app.core.database import TestCaseHistory
            recent_logs = db.query(TestCaseHistory).filter(TestCaseHistory.case_id == task_id).order_by(TestCaseHistory.created_at.desc()).limit(3).all()
            if recent_logs:
                history = [{"role": "assistant" if "AI" in h.change_summary else "user", "content": h.change_summary} for h in recent_logs]
            db.close()

            plan = await Planner.generate(url, goal, generation_mode=generation_mode, platform=platform, platform_config=platform_config, credentials=credentials, group_id=group_id, config_map_id=config_map_id, history=history)
            plan_json = json.dumps(plan.model_dump())
            
            db = SessionLocal()
            task = db.query(Task).filter(Task.id == task_id).first()
            if task:
                task.plan = plan_json
                task.status = "ready"
                db.commit()
            db.close()
            redis_client.publish(f"task:{task_id}:stream", json.dumps({"status": "plan_generated", "task_id": task_id, "plan": plan.model_dump()}))
        except Exception as e:
            logger.error(f"Planning failed: {str(e)}")
            db = SessionLocal()
            task = db.query(Task).filter(Task.id == task_id).first()
            if task:
                task.status = "failed"
                task.failure_reason = f"Planning failed: {str(e)}"
                db.commit()
            db.close()
            redis_client.publish(f"task:{task_id}:stream", json.dumps({"status": "failed", "task_id": task_id, "error": str(e), "video_url": video_url}))
    try: asyncio.run(run_planning())
    finally: task_id_var.reset(token)

@celery_app.task(name="execute_test_case_task")
def execute_test_case_task(run_id: str):
    """Executes a Crafted Test Case (Python script) in Docker."""
    token = task_id_var.set(run_id)
    db = SessionLocal()
    run = db.query(TestCaseRun).filter(TestCaseRun.id == run_id).first()
    if not run:
        task_id_var.reset(token); db.close(); return
    
    case_id, url = run.case_id, run.url
    
    # Locate script
    script_path = None
    for group_dir in SCRIPTS_DIR.glob("group_*"):
        for scope in ["shared", "private"]:
            d = group_dir / scope
            case_dir = d / case_id
            f = case_dir / f"test_{case_id}.py"
            if f.exists(): script_path = f; break
            f = d / f"{case_id}.py"
            if f.exists(): script_path = f; break
        if script_path: break

    if not script_path:
        run.status = "failed"; run.failure_reason = "Script not found"; db.commit()
        db.close(); task_id_var.reset(token); return

    logger.info(f"Triggering Docker Runner for Test Run {run_id} (Script: {case_id})")

    run.status = "running"; run.started_at = datetime.utcnow(); db.commit()
    start_event = {
        "status": "running",
        "run_id": run_id,
        "message": "Docker executor started"
    }
    redis_client.set(f"test_run:{run_id}:latest", json.dumps(start_event), ex=3600)
    redis_client.publish(f"test_run:{run_id}:stream", json.dumps(start_event))
    
    try:
        staged_script = _stage_test_script_for_run(script_path, run_id)
        staged_script_name = staged_script.name
        staged_config = staged_script.parent / f"{case_id}.json"
        if staged_config.exists():
            try:
                config_data = json.loads(staged_config.read_text(encoding="utf-8"))
            except Exception:
                config_data = {}
            if run.platform_config:
                try:
                    config_data["platform_config"] = json.loads(run.platform_config)
                except Exception:
                    config_data["platform_config"] = {}
            staged_config.write_text(json.dumps(config_data, indent=2), encoding="utf-8")

        # Start execution container
        DockerManager.start_container(run_id)
        
        # Prepare environment
        env = {"TASK_ID": run_id, "TARGET_URL": url}
        if run.credential:
            if run.credential.username:
                env["USERNAME"] = run.credential.username
            if run.credential.password:
                env["PASSWORD"] = run.credential.password
            if run.credential.email_user:
                env["EMAIL_USER"] = run.credential.email_user
            if run.credential.email_pass:
                env["EMAIL_PASS"] = run.credential.email_pass
            if run.credential.pop3_server:
                env["POP3_SERVER"] = run.credential.pop3_server
        if run.platform_config:
            try:
                platform_config = json.loads(run.platform_config)
                env["MOBILE_UDID"] = platform_config.get("udid") or platform_config.get("device_id") or ""
                env["MOBILE_APPIUM_URL"] = platform_config.get("appium_url") or platform_config.get("server_url") or ""
                env["MOBILE_PLATFORM"] = platform_config.get("platform") or ""
            except Exception:
                pass
        
        # Execute the staged script from the mounted report directory so any
        # generated Allure output and normalized source stay with this run.
        cmd = f"cd /app/reports/{run_id} && python3 /app/reports/{run_id}/source/{staged_script_name}"
        exit_code, output = DockerManager.run_command_ex(run_id, cmd, env=env)
        
        run.status = "completed" if exit_code == 0 else "failed"
        if exit_code != 0:
            run.failure_reason = f"Script exited with code {exit_code}\n\n{output[-2000:]}"
        else:
            report_exit, report_output = DockerManager.run_command_ex(
                run_id,
                f"allure generate /app/reports/{run_id}/allure-results -o /app/reports/{run_id}/allure-report --clean",
                env=env
            )
            if report_exit == 0:
                run.report_url = f"/reports/{run_id}/allure-report/index.html"
            else:
                logger.warning(f"Allure report generation failed for {run_id}: {report_output[-1000:]}")
        run.finished_at = datetime.utcnow()
        db.commit()
        final_event = {
            "status": run.status, 
            "run_id": run_id, 
            "message": "Script execution finished",
            "report_url": run.report_url,
            "error": run.failure_reason
        }
        redis_client.set(f"test_run:{run_id}:latest", json.dumps(final_event), ex=3600)
        redis_client.publish(f"test_run:{run_id}:stream", json.dumps(final_event))
    except Exception as e:
        logger.error(f"Docker script execution failed: {e}")
        run.status = "failed"; run.failure_reason = str(e); run.finished_at = datetime.utcnow()
        db.commit()
        redis_client.publish(f"test_run:{run_id}:stream", json.dumps({"status": "failed", "run_id": run_id, "error": str(e)}))
    finally:
        DockerManager.stop_container(run_id)
        db.close()
        task_id_var.reset(token)

_rag_engine_instance = None
def get_rag_engine():
    global _rag_engine_instance
    if _rag_engine_instance is None:
        from app.engine.rag_engine import RAGEngine
        _rag_engine_instance = RAGEngine(); _rag_engine_instance.load_index()
        _rag_engine_instance.query("warmup", top_n=1)
    return _rag_engine_instance

@celery_app.task(name="query_knowledge_task")
def query_knowledge_task(query, session_id):
    engine = get_rag_engine()
    try:
        res = engine.query(query)
        result_data = {"status": "completed", "answer": res["answer"], "sources": [{"file": ns.node.metadata.get("file", "Unknown"), "content": ns.node.get_content()[:200]} for ns in res["sources"]]}
        redis_client.set(f"kb:session:{session_id}", json.dumps(result_data), ex=3600)
    except Exception as e:
        redis_client.set(f"kb:session:{session_id}", json.dumps({"status": "failed", "error": str(e)}), ex=3600)

@celery_app.task(name="generate_test_case_task")
def generate_test_case_task(prompt, history, session_id, url="http://10.160.13.190", group_id=None, config_map_id=None, platform="web"):
    async def run_gen():
        try:
            plan = await Planner.generate(url=url, goal=prompt, history=history, group_id=group_id, config_map_id=config_map_id, platform=platform)
            redis_client.set(f"test_case:session:{session_id}", json.dumps({"status": "completed", "test_case_name": plan.test_case_name, "steps": [s.model_dump() for s in plan.steps]}), ex=3600)
        except Exception as e:
            redis_client.set(f"test_case:session:{session_id}", json.dumps({"status": "failed", "error": str(e)}), ex=3600)
    try: asyncio.run(run_gen())
    except Exception as e: logger.error(f"Test case generation task runner failed: {e}")

@celery_app.task(name="execute_direct_script_task")
def execute_direct_script_task(script_id, run_id):
    from app.core.config import SCRIPTS_DIR
    import uuid
    
    db = SessionLocal()
    run = db.query(ScriptRun).get(run_id)
    if not run:
        db.close()
        return
    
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
        run.status = "failed"
        run.logs = "Error: Python script file not found on disk."
        run.finished_at = datetime.utcnow()
        db.commit()
        db.close()
        return

    # 2. Prepare container
    exec_id = f"direct_{script_id}_{uuid.uuid4().hex[:4]}"
    accumulated_logs = ""
    
    try:
        DockerManager.start_container(exec_id)
        
        # 3. Copy scripts to container (Workaround for volume mounting issues in DooD)
        rel_dir = f"scripts/group_{group_id}/{scope_path}"
        container_script_path = f"/app/{rel_dir}/{script_id}.py"
        container_json_path = f"/app/{rel_dir}/{script_id}.json"
        
        DockerManager.put_file_to_container(exec_id, script_path, container_script_path)
        
        json_path = script_path.with_suffix(".json")
        if json_path.exists():
            DockerManager.put_file_to_container(exec_id, json_path, container_json_path)
            
        assets_dir = script_path.parent / script_id
        if assets_dir.exists() and assets_dir.is_dir():
            DockerManager.put_directory_to_container(exec_id, assets_dir, f"/app/{rel_dir}")

        cmd = f"bash -c 'cd /app/{rel_dir} && python3 {script_id}.py'"
        
        accumulated_logs += f"--- Starting Direct Execution: {script_id} ---\n"
        output_gen = DockerManager.run_command_stream(exec_id, cmd)
        
        for chunk in output_gen:
            if chunk:
                text = chunk.decode('utf-8', errors='ignore')
                accumulated_logs += text
                # We update periodically or just at the end? Let's do a periodic sync to DB if needed
                # For now, just at the end for simplicity, or we could use Redis for live stream
                redis_client.publish(f"script_run:{run_id}:stream", text)
                
        run.status = "completed"
        accumulated_logs += "\n--- Execution Finished ---"
    except Exception as e:
        run.status = "failed"
        accumulated_logs += f"\n--- Execution Error: {str(e)} ---"
    finally:
        run.logs = accumulated_logs
        run.finished_at = datetime.utcnow()
        db.commit()
        db.close()
        DockerManager.stop_container(exec_id)

@celery_app.task(name="execute_automation_task")
def execute_automation_task(task_id, resume: bool = False):
    token = task_id_var.set(task_id)
    
    db = SessionLocal()
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        logger.error(f"Task {task_id} not found.")
        task_id_var.reset(token)
        db.close()
        return

    url = task.url
    goal = task.goal
    group_id = task.group_id
    platform = task.platform
    platform_config = task.platform_config
    plan_data = json.loads(task.plan) if task.plan else None
    db.close()

    logger.info(f"Consuming execution task: {task_id}")
    
    async def run_mission():
        async def on_step(sd):
            redis_client.set(f"task:{task_id}:latest", json.dumps(sd), ex=3600)
            redis_client.publish(f"task:{task_id}:stream", json.dumps(sd))

            # Update heartbeat on each step
            db = SessionLocal()
            task = db.query(Task).filter(Task.id == task_id).first()
            if task:
                task.heartbeat_at = datetime.utcnow()
                state = get_or_create_execution_state(db, task_id)
                state.heartbeat_at = task.heartbeat_at
                db.commit()
            db.close()

        supervisor = StreamingSupervisor(task_id=task_id, on_step=on_step)
        redis_client.hset(f"task:{task_id}", mapping={"status": "running"})
        
        # Fetch credentials and settings from database
        email_creds = None
        enable_uiux = True
        language = "English"
        db = SessionLocal()
        try:
            task = db.query(Task).filter(Task.id == task_id).first()
            if task:
                enable_uiux = task.enable_uiux
                platform = task.platform
                platform_config = task.platform_config
                language = task.language or "English"
                task.status = "running"
                task.started_at = task.started_at or datetime.utcnow()
                task.heartbeat_at = datetime.utcnow()
                get_or_create_execution_state(db, task_id).heartbeat_at = task.heartbeat_at
                db.commit()
                if task.credential:
                    # Prepare credentials for supervisor
                    email_creds = {
                        "u": task.credential.username,
                        "p": task.credential.password,
                        "eu": task.credential.email_user,
                        "ep": task.credential.email_pass,
                        "pop3": task.credential.pop3_server or "pop.gmail.com"
                    }
                    logger.info(f"Loaded credentials from vault: {task.credential.name}")
        except Exception as e:
            logger.error(f"Error loading task details: {e}")
        finally:
            db.close()

        try:
            logger.info(f"Entering orchestration loop ({platform}). UIUX Verification: {enable_uiux}")
            final_verified = await supervisor.run_execution(
                url=url, 
                goal=goal, 
                plan=plan_data, 
                platform=platform,
                platform_config=platform_config,
                group_id=group_id, 
                email_creds=email_creds, 
                enable_uiux=enable_uiux,
                language=language,
                resume=resume,
            )
            
            db = SessionLocal()
            t = db.query(Task).filter(Task.id == task_id).first()
            video_url = _execution_video_url(task_id)
            if t: 
                t.status = "achieved" if final_verified else "completed"
                t.finished_at = datetime.utcnow()
                if video_url:
                    t.video_url = video_url
                db.commit()
            db.close()
            
            terminal_status = "achieved" if final_verified else "completed"
            redis_client.publish(f"task:{task_id}:stream", json.dumps({"status": terminal_status, "task_id": task_id, "video_url": video_url}))
            logger.info("Execution sequence complete.")
        except Exception as e:
            import traceback
            error_details = traceback.format_exc()
            category = classify_failure(e)
            terminal_status = status_for_failure_category(category)
            logger.error(f"Execution failed: {str(e)}\n{error_details}")
            db_err = SessionLocal()
            t = db_err.query(Task).filter(Task.id == task_id).first()
            if t:
                state = db_err.query(TaskExecutionState).filter(TaskExecutionState.task_id == task_id).first()
                category = state.failure_category if state and state.failure_category else classify_failure(e)
                terminal_status = status_for_failure_category(category)
                t.status = terminal_status
                t.failure_reason = json.dumps({
                    "category": category,
                    "status": terminal_status,
                    "message": str(e),
                    "details": error_details,
                    "execution_state": execution_state_to_summary(state),
                })
                t.finished_at = datetime.utcnow()
                video_url = _execution_video_url(task_id)
                if video_url:
                    t.video_url = video_url
                db_err.commit()
            db_err.close()
            redis_client.publish(
                f"task:{task_id}:stream",
                json.dumps({
                    "status": terminal_status,
                    "task_id": task_id,
                    "error": str(e),
                    "failure_category": category,
                    "video_url": _execution_video_url(task_id),
                }),
            )
        finally:
            DockerManager.stop_container(task_id)

    try:
        asyncio.run(run_mission())
    finally:
        # Critical fix: ensure reset is executed within the same synchronous context
        task_id_var.reset(token)
