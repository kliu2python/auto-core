import asyncio
import json
import logging
from datetime import datetime
from typing import List

from app.core.database import SessionLocal, Task, MobileResourceLock, TaskExecutionState
from app.core.config import redis_client, MISSION_TIMEOUT_SECONDS, MISSION_CHECK_INTERVAL

logger = logging.getLogger("TimeoutMonitor")

# Configuration from config module
TIMEOUT_SECONDS = MISSION_TIMEOUT_SECONDS  # 30 min default
CHECK_INTERVAL = MISSION_CHECK_INTERVAL  # 30 sec


class TimeoutMonitor:
    """Background service to detect and fail stuck missions"""

    def __init__(self):
        self.running = False

    async def start(self):
        """Start the timeout monitoring loop"""
        self.running = True
        logger.info(f"TimeoutMonitor started (check interval: {CHECK_INTERVAL}s, timeout: {TIMEOUT_SECONDS}s)")

        while self.running:
            try:
                await self.check_timeouts()
                await asyncio.sleep(CHECK_INTERVAL)
            except asyncio.CancelledError:
                logger.info("TimeoutMonitor stopped")
                break
            except Exception as e:
                logger.error(f"Timeout monitor error: {e}")
                await asyncio.sleep(CHECK_INTERVAL)

    async def stop(self):
        """Stop the timeout monitor"""
        self.running = False

    async def check_timeouts(self):
        """Check all running and planning tasks for timeout"""
        db = SessionLocal()
        try:
            # Check running, planning, and ready tasks (ready tasks might hold mobile locks)
            running_tasks: List[Task] = db.query(Task).filter(
                Task.status.in_(["running", "planning", "ready"])
            ).all()

            for task in running_tasks:
                timeout_val = task.timeout_seconds or TIMEOUT_SECONDS
                # Use heartbeat_at if available, otherwise use started_at, then created_at
                last_activity = task.heartbeat_at or task.started_at or task.created_at

                if last_activity is None:
                    continue  # Skip if no timestamp available

                elapsed = (datetime.utcnow() - last_activity).total_seconds()

                if elapsed > timeout_val:
                    await self._handle_timeout(db, task, timeout_val, elapsed)
        finally:
            db.close()

    async def _handle_timeout(self, db, task, timeout_val, elapsed):
        """Recover or fail a task after heartbeat timeout."""
        logger.warning(f"Task {task.id} timed out after {elapsed:.0f}s (limit: {timeout_val}s)")

        state = db.query(TaskExecutionState).filter(TaskExecutionState.task_id == task.id).first()
        if not state:
            state = TaskExecutionState(task_id=task.id)
            db.add(state)

        failure_reason = (
            f"Mission timeout: No activity for {elapsed:.0f}s (limit: {timeout_val}s). "
            f"Last heartbeat: {task.heartbeat_at.isoformat() if task.heartbeat_at else 'N/A'}."
        )

        if task.status == "running" and (state.recovery_attempts or 0) < (state.max_recovery_attempts or 5):
            state.failure_category = "mission_timeout"
            state.last_error = failure_reason
            state.recovery_attempts = (state.recovery_attempts or 0) + 1
            state.recovery_started_at = datetime.utcnow()
            task.status = "recovering"
            task.failure_reason = failure_reason
            task.heartbeat_at = datetime.utcnow()
            db.commit()

            try:
                from app.engine.docker_executor import DockerManager
                DockerManager.stop_container(task.id)
                logger.info(f"Container stopped for recovering task {task.id}")
            except Exception as e:
                logger.error(f"Failed to stop container for task {task.id}: {e}")

            try:
                from app.engine.worker import execute_automation_task
                execute_automation_task.delay(task.id, resume=True)
            except Exception as e:
                logger.error(f"Failed to requeue recovery for task {task.id}: {e}")

            redis_client.publish(f"task:{task.id}:stream", json.dumps({
                "status": "recovering",
                "task_id": task.id,
                "error": failure_reason,
                "recovery_attempts": state.recovery_attempts,
                "failure_category": "mission_timeout"
            }))
            return

        task.status = "failed"
        task.failure_reason = failure_reason
        task.finished_at = datetime.utcnow()
        state.failure_category = "mission_timeout"
        state.last_error = failure_reason
        
        # Release mobile lock if any
        db.query(MobileResourceLock).filter(MobileResourceLock.task_id == task.id).delete()
        
        db.commit()

        # Publish failure event to Redis (for WebSocket notification)
        redis_client.publish(f"task:{task.id}:stream", json.dumps({
            "status": "failed",
            "task_id": task.id,
            "error": task.failure_reason
        }))

        # Stop any running container
        try:
            from app.engine.docker_executor import DockerManager
            DockerManager.stop_container(task.id)
            logger.info(f"Container stopped for task {task.id}")
        except Exception as e:
            logger.error(f"Failed to stop container for task {task.id}: {e}")


# Global instance for lifespan management
_timeout_monitor = None
_monitor_task = None


async def start_timeout_monitor():
    """Start the timeout monitor background task"""
    global _timeout_monitor, _monitor_task

    if _timeout_monitor is None:
        _timeout_monitor = TimeoutMonitor()
        _monitor_task = asyncio.create_task(_timeout_monitor.start())

    return _monitor_task


async def stop_timeout_monitor():
    """Stop the timeout monitor"""
    global _timeout_monitor, _monitor_task

    if _timeout_monitor:
        await _timeout_monitor.stop()
        _timeout_monitor = None

    if _monitor_task:
        _monitor_task.cancel()
        try:
            await _monitor_task
        except asyncio.CancelledError:
            pass
        _monitor_task = None
