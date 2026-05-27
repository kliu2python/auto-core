import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from sqlalchemy.orm import Session

from app.core.database import SessionLocal, TaskExecutionState


RECOVERABLE_FAILURES = {
    "ai_inference_error",
    "screenshot_error",
    "element_not_found",
    "no_ui_progress",
    "loading_timeout",
    "browser_or_container_error",
}

TERMINAL_FAILURES = {
    "mission_timeout",
    "terminal_business_error",
}


def classify_failure(error: Any, prosecutor_result: Any = None) -> str:
    """Classify common executor failures into stable categories."""
    if prosecutor_result is not None:
        reason = str(getattr(prosecutor_result, "reason", "") or "")
        if getattr(prosecutor_result, "is_loading", False):
            return "loading_timeout"
        if "not found" in reason.lower() or "missing" in reason.lower():
            return "element_not_found"

    text = str(error or "").lower()
    if "mission timeout" in text:
        return "mission_timeout"
    if any(s in text for s in ("openai", "rate limit", "ai inference", "chat.completions", "llm", "model")):
        return "ai_inference_error"
    if any(s in text for s in ("screenshot", "empty image", "image binary", "capture")):
        return "screenshot_error"
    if any(s in text for s in ("element not found", "locator", "selector", "strict mode violation", "no node")):
        return "element_not_found"
    if any(s in text for s in ("stuck", "ui did not change", "without progress", "no progress")):
        return "no_ui_progress"
    if any(s in text for s in ("loading", "timeout", "timed out", "navigation")):
        return "loading_timeout"
    if any(s in text for s in ("container", "browser", "playwright", "chrome", "target closed", "connection refused")):
        return "browser_or_container_error"
    if any(s in text for s in ("terminal error", "business", "blocked", "invalid credentials", "permission denied")):
        return "terminal_business_error"
    return "terminal_business_error"


def status_for_failure_category(category: Optional[str]) -> str:
    """Map failure categories to user-facing mission status."""
    return "failed"


def _json_loads(value: Optional[str], default: Any) -> Any:
    if not value:
        return default
    try:
        return json.loads(value)
    except Exception:
        return default


def execution_state_to_summary(state: Optional[TaskExecutionState]) -> Dict[str, Any]:
    if not state:
        return {
            "current_step_index": 0,
            "current_action_index": 0,
            "completed_steps": [],
            "failure_category": None,
            "recovery_attempts": 0,
            "max_recovery_attempts": 5,
            "last_error": None,
        }
    return {
        "current_step_index": state.current_step_index or 0,
        "current_action_index": state.current_action_index or 0,
        "completed_steps": _json_loads(state.completed_steps, []),
        "failure_category": state.failure_category,
        "recovery_attempts": state.recovery_attempts or 0,
        "max_recovery_attempts": state.max_recovery_attempts or 5,
        "last_error": state.last_error,
        "last_snapshot_path": state.last_snapshot_path,
        "heartbeat_at": state.heartbeat_at.isoformat() if state.heartbeat_at else None,
        "last_checkpoint_at": state.last_checkpoint_at.isoformat() if state.last_checkpoint_at else None,
        "recovery_started_at": state.recovery_started_at.isoformat() if state.recovery_started_at else None,
        "recovery_finished_at": state.recovery_finished_at.isoformat() if state.recovery_finished_at else None,
    }


def get_or_create_execution_state(db: Session, task_id: str) -> TaskExecutionState:
    state = db.query(TaskExecutionState).filter(TaskExecutionState.task_id == task_id).first()
    if state:
        return state
    state = TaskExecutionState(task_id=task_id)
    db.add(state)
    db.commit()
    db.refresh(state)
    return state


def load_execution_context(task_id: str) -> Dict[str, Any]:
    db = SessionLocal()
    try:
        state = db.query(TaskExecutionState).filter(TaskExecutionState.task_id == task_id).first()
        if not state:
            return {
                "current_step_index": 0,
                "current_action_index": 0,
                "completed_steps": [],
                "history": [],
                "banned_actions": [],
                "recovery_attempts": 0,
                "max_recovery_attempts": 5,
            }
        history = _json_loads(state.history, [])
        banned = [
            f"Action: {h.get('action')}, Target: {h.get('element')}"
            for h in history
            if h.get("error") or h.get("success") is False
        ]
        return {
            "current_step_index": state.current_step_index or 0,
            "current_action_index": state.current_action_index or 0,
            "completed_steps": _json_loads(state.completed_steps, []),
            "history": history,
            "banned_actions": list(dict.fromkeys(banned)),
            "last_error": state.last_error,
            "failure_category": state.failure_category,
            "recovery_attempts": state.recovery_attempts or 0,
            "max_recovery_attempts": state.max_recovery_attempts or 5,
        }
    finally:
        db.close()


def save_execution_checkpoint(
    task_id: str,
    *,
    current_step_index: Optional[int] = None,
    current_action_index: Optional[int] = None,
    completed_steps: Optional[List[int]] = None,
    history: Optional[List[Dict[str, Any]]] = None,
    last_snapshot_path: Optional[Path | str] = None,
    last_error: Optional[str] = None,
    failure_category: Optional[str] = None,
    recovery_attempts: Optional[int] = None,
    recovery_started_at: Optional[datetime] = None,
    recovery_finished_at: Optional[datetime] = None,
) -> TaskExecutionState:
    db = SessionLocal()
    try:
        state = get_or_create_execution_state(db, task_id)
        if current_step_index is not None:
            state.current_step_index = current_step_index
        if current_action_index is not None:
            state.current_action_index = current_action_index
        if completed_steps is not None:
            state.completed_steps = json.dumps(sorted(set(completed_steps)))
        if history is not None:
            state.history = json.dumps(history[-25:])
        if last_snapshot_path is not None:
            state.last_snapshot_path = str(last_snapshot_path)
        if last_error is not None:
            state.last_error = last_error
        if failure_category is not None:
            state.failure_category = failure_category
        if recovery_attempts is not None:
            state.recovery_attempts = recovery_attempts
        if recovery_started_at is not None:
            state.recovery_started_at = recovery_started_at
        if recovery_finished_at is not None:
            state.recovery_finished_at = recovery_finished_at
        state.heartbeat_at = datetime.utcnow()
        state.last_checkpoint_at = datetime.utcnow()
        db.commit()
        db.refresh(state)
        return state
    finally:
        db.close()


def append_execution_event(task_id: str, event: Dict[str, Any]) -> None:
    event = {"timestamp": datetime.utcnow().isoformat(), **event}
    report_dir = Path("reports") / task_id
    try:
        from app.core.config import REPORTS_DIR

        report_dir = REPORTS_DIR / task_id
    except Exception:
        pass
    report_dir.mkdir(parents=True, exist_ok=True)
    path = report_dir / "execution_events.json"
    events = []
    if path.exists():
        try:
            events = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            events = []
    events.append(event)
    path.write_text(json.dumps(events, indent=2), encoding="utf-8")
