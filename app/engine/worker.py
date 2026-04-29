import asyncio
import json
import logging
from datetime import datetime
from app.core.celery_app import celery_app
from app.engine.agent import StreamingSupervisor, Planner
from app.core.config import redis_client, REPORTS_DIR
from app.engine.docker_executor import DockerManager
from app.core.database import SessionLocal, Task, ScriptRun
from app.core.logging_config import task_id_var

logger = logging.getLogger("Worker")
logger.setLevel(logging.INFO)

@celery_app.task(name="generate_planning_task")
def generate_planning_task(url, goal, task_id, generation_mode="fuzzy", config_map_id=None):
    # Set context for the current Worker thread
    token = task_id_var.set(task_id)
    logger.info(f"Consuming planning task. Mode: {generation_mode}")
    
    async def run_planning():
        try:
            db = SessionLocal()
            task = db.query(Task).filter(Task.id == task_id).first()
            credentials = None
            history = None
            group_id = task.group_id if task else None
            platform = task.platform if task else "web"
            
            if task:
                if task.credential:
                    credentials = {
                        "u": task.credential.username,
                        "p": task.credential.password
                    }
                
                # Fetch recent execution history for context (especially important for replan)
                from app.core.database import TestCaseHistory
                recent_logs = db.query(TestCaseHistory).filter(TestCaseHistory.case_id == task_id).order_by(TestCaseHistory.created_at.desc()).limit(3).all()
                if recent_logs:
                    history = [{"role": "assistant" if "AI" in h.change_summary else "user", "content": h.change_summary} for h in recent_logs]

            db.close()

            plan = await Planner.generate(url, goal, generation_mode=generation_mode, platform=platform, credentials=credentials, group_id=group_id, config_map_id=config_map_id, history=history)
            plan_json = json.dumps(plan.model_dump())
            
            db = SessionLocal()
            task = db.query(Task).filter(Task.id == task_id).first()
            if task:
                task.plan = plan_json
                task.status = "ready"
                db.commit()
            db.close()
            
            redis_client.publish(f"task:{task_id}:stream", json.dumps({
                "status": "plan_generated", 
                "task_id": task_id, 
                "plan": plan.model_dump()
            }))
            logger.info(f"Strategy generated and published.")
        except Exception as e:
            logger.error(f"Planning failed: {str(e)}")

    try:
        asyncio.run(run_planning())
    finally:
        # Critical fix: ensure reset is executed within the same synchronous context
        task_id_var.reset(token)
from app.engine.rag_engine import RAGEngine

# Global shared RAG Engine
_rag_engine_instance = None

def get_rag_engine():
    global _rag_engine_instance
    if _rag_engine_instance is None:
        logger.info("Initializing Global RAG Engine and loading index...")
        _rag_engine_instance = RAGEngine()
        _rag_engine_instance.load_index()
        # Warm up BM25 too
        _rag_engine_instance.query("warmup", top_n=1)
    return _rag_engine_instance

# Trigger pre-warming disabled for debugging
try:
    if False:
        import threading
        def warm():
            get_rag_engine()
            logger.info("RAG Engine Pre-warmed and ready.")
        threading.Thread(target=warm, daemon=True).start()
except:
    pass

@celery_app.task(name="query_knowledge_task")
def query_knowledge_task(query, session_id):
    import time
    start_time = time.time()
    engine = get_rag_engine()
    try:
        res = engine.query(query)
        duration = time.time() - start_time
        # Format sources for JSON
        sources = []
        for ns in res["sources"]:
            sources.append({
                "file": ns.node.metadata.get("file", "Unknown"),
                "section": ns.node.metadata.get("section", "Root"),
                "content": ns.node.get_content()[:200] + "..."
            })
        
        # Store result in Redis for frontend polling
        result_data = {
            "status": "completed",
            "answer": res["answer"],
            "sources": sources,
            "duration": round(duration, 2)
        }
        redis_client.set(f"kb:session:{session_id}", json.dumps(result_data), ex=3600)
    except Exception as e:
        duration = time.time() - start_time
        error_data = {"status": "failed", "error": str(e), "duration": round(duration, 2)}
        redis_client.set(f"kb:session:{session_id}", json.dumps(error_data), ex=3600)

@celery_app.task(name="generate_test_case_task")
def generate_test_case_task(prompt, history, session_id, url="http://10.160.13.190", group_id=None, config_map_id=None, platform="web"):
    async def run_gen():
        try:
            plan = await Planner.generate(url=url, goal=prompt, history=history, group_id=group_id, config_map_id=config_map_id, platform=platform)
            result = {
                "status": "completed",
                "test_case_name": plan.test_case_name,
                "steps": [s.model_dump() for s in plan.steps]
            }
            redis_client.set(f"test_case:session:{session_id}", json.dumps(result), ex=3600)
        except Exception as e:
            import traceback
            logger.error(f"Generation error: {traceback.format_exc()}")
            error_data = {"status": "failed", "error": str(e)}
            redis_client.set(f"test_case:session:{session_id}", json.dumps(error_data), ex=3600)
    
    try:
        asyncio.run(run_gen())
    except Exception as e:
        logger.error(f"Test case generation task runner failed: {e}")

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
def execute_automation_task(task_id):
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
                db.commit()
            db.close()

        supervisor = StreamingSupervisor(task_id=task_id, on_step=on_step)
        redis_client.hset(f"task:{task_id}", mapping={"status": "running"})
        
        # Fetch credentials and settings from database
        email_creds = None
        enable_uiux = True
        db = SessionLocal()
        try:
            task = db.query(Task).filter(Task.id == task_id).first()
            if task:
                enable_uiux = task.enable_uiux
                platform = task.platform
                platform_config = task.platform_config
                if task.credential:
                    # Prepare credentials for supervisor
                    email_creds = {
                        "u": task.credential.username,
                        "p": task.credential.password,
                        "eu": task.credential.email_user,
                        "ep": task.credential.email_pass
                    }
                    logger.info(f"Loaded credentials from vault: {task.credential.name}")
        except Exception as e:
            logger.error(f"Error loading task details: {e}")
        finally:
            db.close()

        try:
            logger.info(f"Entering orchestration loop ({platform}). UIUX Verification: {enable_uiux}")
            await supervisor.run_execution(
                url=url, 
                goal=goal, 
                plan=plan_data, 
                platform=platform,
                platform_config=platform_config,
                group_id=group_id, 
                email_creds=email_creds, 
                enable_uiux=enable_uiux
            )
            
            db = SessionLocal()
            t = db.query(Task).filter(Task.id == task_id).first()
            if t: 
                t.status = "completed"
                t.finished_at = datetime.utcnow()
                # Update video_url if file exists
                video_file = REPORTS_DIR / task_id / "execution.webm"
                if video_file.exists():
                    t.video_url = f"/reports/{task_id}/execution.webm"
                db.commit()
            db.close()
            
            redis_client.publish(f"task:{task_id}:stream", json.dumps({"status": "completed", "task_id": task_id}))
            logger.info("Execution sequence complete.")
        except Exception as e:
            import traceback
            error_details = traceback.format_exc()
            logger.error(f"Execution failed: {str(e)}\n{error_details}")
            db_err = SessionLocal()
            t = db_err.query(Task).filter(Task.id == task_id).first()
            if t:
                t.status = "failed"
                t.failure_reason = f"{str(e)}\n{error_details}"
                t.finished_at = datetime.utcnow()
                db_err.commit()
            db_err.close()
            redis_client.publish(f"task:{task_id}:stream", json.dumps({"status": "failed", "task_id": task_id, "error": str(e)}))
        finally:
            DockerManager.stop_container(task_id)

    try:
        asyncio.run(run_mission())
    finally:
        # Critical fix: ensure reset is executed within the same synchronous context
        task_id_var.reset(token)
