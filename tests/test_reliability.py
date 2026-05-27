import asyncio
import json
from datetime import datetime, timedelta

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.database import Base, Task, TaskExecutionState, User
from app.engine import reliability
from app.engine.reliability import (
    classify_failure,
    load_execution_context,
    save_execution_checkpoint,
    status_for_failure_category,
)
from app.core.timeout_monitor import TimeoutMonitor


def _session_factory(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'reliability.db'}", connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=engine)
    return sessionmaker(autocommit=False, autoflush=False, bind=engine), engine


def test_failure_classification_representative_errors():
    assert classify_failure("OpenAI rate limit while calling chat.completions") == "ai_inference_error"
    assert classify_failure("Empty image binary passed to Thinker") == "screenshot_error"
    assert classify_failure("Element not found for locator #login") == "element_not_found"
    assert classify_failure("Aborting: Stuck for 5 actions without progress") == "no_ui_progress"
    assert classify_failure("Navigation timed out while loading") == "loading_timeout"
    assert classify_failure("Playwright browser target closed") == "browser_or_container_error"
    assert classify_failure("Mission timeout: No activity") == "mission_timeout"
    assert classify_failure("AI reported terminal error: invalid credentials") == "terminal_business_error"


def test_terminal_business_error_maps_to_failed_status():
    assert status_for_failure_category("terminal_business_error") == "failed"
    assert status_for_failure_category("browser_or_container_error") == "failed"


def test_checkpoint_save_load_and_context_reconstruction(monkeypatch, tmp_path):
    SessionLocal, _ = _session_factory(tmp_path)
    monkeypatch.setattr(reliability, "SessionLocal", SessionLocal)

    db = SessionLocal()
    db.add(Task(id="task_state", goal="goal", url="http://example.test", status="running"))
    db.commit()
    db.close()

    save_execution_checkpoint(
        "task_state",
        current_step_index=2,
        current_action_index=3,
        completed_steps=[0, 1],
        history=[
            {"action": "click", "element": "@e1", "success": True},
            {"action": "click", "element": "@e2", "success": False, "error": "not found"},
        ],
        last_snapshot_path=tmp_path / "snap.png",
        last_error="not found",
        failure_category="element_not_found",
        recovery_attempts=1,
    )

    context = load_execution_context("task_state")
    assert context["current_step_index"] == 2
    assert context["current_action_index"] == 3
    assert context["completed_steps"] == [0, 1]
    assert context["history"][-1]["error"] == "not found"
    assert "Action: click, Target: @e2" in context["banned_actions"]
    assert context["failure_category"] == "element_not_found"
    assert context["recovery_attempts"] == 1


def test_timeout_monitor_stale_running_task_requeues_recovery(monkeypatch, tmp_path):
    SessionLocal, _ = _session_factory(tmp_path)

    import app.core.timeout_monitor as timeout_monitor

    monkeypatch.setattr(timeout_monitor, "SessionLocal", SessionLocal)

    published = []
    stopped = []
    delayed = []

    class RedisStub:
        def publish(self, channel, payload):
            published.append((channel, json.loads(payload)))

    class DockerStub:
        @staticmethod
        def stop_container(task_id):
            stopped.append(task_id)

    class ExecuteStub:
        @staticmethod
        def delay(task_id, resume=False):
            delayed.append((task_id, resume))

    monkeypatch.setattr(timeout_monitor, "redis_client", RedisStub())

    import app.engine.docker_executor as docker_executor
    import app.engine.worker as worker

    monkeypatch.setattr(docker_executor, "DockerManager", DockerStub)
    monkeypatch.setattr(worker, "execute_automation_task", ExecuteStub)

    db = SessionLocal()
    db.add(Task(
        id="task_timeout",
        status="running",
        goal="goal",
        url="http://example.test",
        created_at=datetime.utcnow() - timedelta(minutes=10),
        started_at=datetime.utcnow() - timedelta(minutes=10),
        heartbeat_at=datetime.utcnow() - timedelta(minutes=10),
        timeout_seconds=1,
    ))
    db.commit()
    db.close()

    asyncio.run(TimeoutMonitor().check_timeouts())

    db = SessionLocal()
    task = db.query(Task).filter(Task.id == "task_timeout").first()
    state = db.query(TaskExecutionState).filter(TaskExecutionState.task_id == "task_timeout").first()
    db.close()

    assert task.status == "recovering"
    assert state.recovery_attempts == 1
    assert delayed == [("task_timeout", True)]
    assert stopped == ["task_timeout"]
    assert published[0][1]["status"] == "recovering"


def test_timeout_monitor_exhausted_task_fails(monkeypatch, tmp_path):
    SessionLocal, _ = _session_factory(tmp_path)

    import app.core.timeout_monitor as timeout_monitor

    monkeypatch.setattr(timeout_monitor, "SessionLocal", SessionLocal)
    monkeypatch.setattr(timeout_monitor, "redis_client", type("RedisStub", (), {"publish": lambda self, c, p: json.loads(p)})())

    import app.engine.docker_executor as docker_executor

    monkeypatch.setattr(docker_executor, "DockerManager", type("DockerStub", (), {"stop_container": staticmethod(lambda task_id: None)}))

    db = SessionLocal()
    db.add(Task(
        id="task_exhausted",
        status="running",
        goal="goal",
        url="http://example.test",
        created_at=datetime.utcnow() - timedelta(minutes=10),
        started_at=datetime.utcnow() - timedelta(minutes=10),
        heartbeat_at=datetime.utcnow() - timedelta(minutes=10),
        timeout_seconds=1,
    ))
    db.add(TaskExecutionState(task_id="task_exhausted", recovery_attempts=5, max_recovery_attempts=5))
    db.commit()
    db.close()

    asyncio.run(TimeoutMonitor().check_timeouts())

    db = SessionLocal()
    task = db.query(Task).filter(Task.id == "task_exhausted").first()
    state = db.query(TaskExecutionState).filter(TaskExecutionState.task_id == "task_exhausted").first()
    db.close()

    assert task.status == "failed"
    assert state.failure_category == "mission_timeout"


def test_single_execute_automation_task_registration():
    import app.engine.worker as worker

    registered = [
        task
        for task in worker.celery_app.tasks.values()
        if getattr(task, "name", None) == "execute_automation_task"
    ]
    assert len(registered) == 1
