import asyncio
import json

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.api import routes
from app.core.database import Base, Task, TaskExecutionState, User


def _session_factory(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'stop_mission.db'}", connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=engine)
    return sessionmaker(autocommit=False, autoflush=False, bind=engine)


def test_stop_task_marks_running_mission_stopped_and_stops_container(monkeypatch, tmp_path):
    SessionLocal = _session_factory(tmp_path)
    stopped = []
    published = []
    cached = []

    class RedisStub:
        def set(self, key, payload, ex=None):
            cached.append((key, json.loads(payload), ex))

        def publish(self, channel, payload):
            published.append((channel, json.loads(payload)))

    class DockerStub:
        @staticmethod
        def stop_container(task_id):
            stopped.append(task_id)

    monkeypatch.setattr(routes, "redis_client", RedisStub())
    monkeypatch.setattr(routes, "DockerManager", DockerStub)

    db = SessionLocal()
    user = User(id=1, username="owner", role="user", hashed_password="x")
    db.add(user)
    db.add(Task(id="task_stop", goal="goal", url="http://example.test", status="running", creator_id=1))
    db.add(TaskExecutionState(task_id="task_stop"))
    db.commit()

    response = asyncio.run(routes.stop_task("task_stop", db=db, current_user=user))

    task = db.query(Task).filter(Task.id == "task_stop").first()
    state = db.query(TaskExecutionState).filter(TaskExecutionState.task_id == "task_stop").first()
    db.close()

    assert response == {"status": "stopped"}
    assert task.status == "stopped"
    assert task.failure_reason == "Stopped by user"
    assert task.finished_at is not None
    assert state.failure_category == "user_stopped"
    assert stopped == ["task_stop"]
    assert cached[0][1]["status"] == "stopped"
    assert published[0][1]["status"] == "stopped"
