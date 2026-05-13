from __future__ import annotations
from pathlib import Path

APP_DIR = Path.home() / ".agent-mobile"
CONFIG_PATH = APP_DIR / "config.json"
CONTEXT_PATH = APP_DIR / "context.json"
SNAPSHOT_PATH = APP_DIR / "last_snapshot.json"

def ensure_app_dir() -> Path:
    APP_DIR.mkdir(parents=True, exist_ok=True)
    return APP_DIR
