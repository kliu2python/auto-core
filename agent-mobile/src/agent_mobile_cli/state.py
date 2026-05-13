from __future__ import annotations
import json
from typing import Any
from .paths import ensure_app_dir, CONFIG_PATH, CONTEXT_PATH, SNAPSHOT_PATH

DEFAULT_CONFIG = {
    "api_base_url": "",
    "auth_token": "",
    "profiles": {},
    "current_profile": "",
}

DEFAULT_CONTEXT = {
    "owner_id": "",
    "pool_id": "",
    "provider": "",
    "provider_device_id": "",
    "device_id": None,
    "claim": {},
    "connection": {},
}

def _load_json(path, default):
    ensure_app_dir()
    if not path.exists():
        return default.copy() if isinstance(default, dict) else default
    return json.loads(path.read_text(encoding="utf-8"))

def _save_json(path, data):
    ensure_app_dir()
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")

def load_config() -> dict[str, Any]:
    data = _load_json(CONFIG_PATH, DEFAULT_CONFIG)
    merged = DEFAULT_CONFIG.copy()
    merged.update(data)
    if "profiles" not in merged:
        merged["profiles"] = {}
    return merged

def save_config(data: dict[str, Any]) -> None:
    _save_json(CONFIG_PATH, data)

def load_context() -> dict[str, Any]:
    data = _load_json(CONTEXT_PATH, DEFAULT_CONTEXT)
    merged = DEFAULT_CONTEXT.copy()
    merged.update(data)
    if "connection" not in merged or merged["connection"] is None:
        merged["connection"] = {}
    if "claim" not in merged or merged["claim"] is None:
        merged["claim"] = {}
    return merged

def save_context(data: dict[str, Any]) -> None:
    _save_json(CONTEXT_PATH, data)

def load_snapshot() -> dict[str, Any]:
    return _load_json(SNAPSHOT_PATH, {})

def save_snapshot(data: dict[str, Any]) -> None:
    _save_json(SNAPSHOT_PATH, data)
