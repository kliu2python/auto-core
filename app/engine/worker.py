import asyncio
import json
import logging
from app.core.celery_app import celery_app
from app.engine.agent import StreamingSupervisor, Planner
from app.core.config import redis_client
from app.engine.docker_executor import DockerManager
from app.core.database import SessionLocal, Task
from app.core.logging_config import task_id_var

logger = logging.getLogger("Worker")
logger.setLevel(logging.INFO)

@celery_app.task(name="generate_planning_task")
def generate_planning_task(url, goal, task_id, generation_mode="fuzzy"):
    # Set context for the current Worker thread
    token = task_id_var.set(task_id)
    logger.info(f"Consuming planning task. Mode: {generation_mode}")
    
    async def run_planning():
        try:
            plan = await Planner.generate(url, goal, generation_mode=generation_mode)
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

# Trigger pre-warming when the module is imported by the worker
try:
    if "worker" in str(logging.getLogger().name).lower() or True:
        # We wrap in a simple check or just call it.
        # Calling it here means as soon as 'celery worker' starts, it loads.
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

@celery_app.task(name="execute_automation_task")
def execute_automation_task(url, goal, group_id, plan_data, task_id):
    token = task_id_var.set(task_id)
    logger.info(f"Consuming execution task.")
    
    async def run_mission():
        async def on_step(sd):
            redis_client.set(f"task:{task_id}:latest", json.dumps(sd), ex=3600)
            redis_client.publish(f"task:{task_id}:stream", json.dumps(sd))

        supervisor = StreamingSupervisor(task_id=task_id, on_step=on_step)
        redis_client.hset(f"task:{task_id}", mapping={"status": "running"})
        
        try:
            logger.info("Entering container orchestration loop.")
            await supervisor.run_execution(url=url, goal=goal, plan=plan_data)
            
            db = SessionLocal()
            t = db.query(Task).filter(Task.id == task_id).first()
            if t: t.status = "completed"; db.commit()
            db.close()
            
            redis_client.publish(f"task:{task_id}:stream", json.dumps({"status": "completed", "task_id": task_id}))
            logger.info("Execution sequence complete.")
        except Exception as e:
            logger.error(f"Execution failed: {str(e)}")
            redis_client.publish(f"task:{task_id}:stream", json.dumps({"status": "failed", "task_id": task_id, "error": str(e)}))
        finally:
            DockerManager.stop_container(task_id)

    try:
        asyncio.run(run_mission())
    finally:
        # Critical fix: ensure reset is executed within the same synchronous context
        task_id_var.reset(token)
