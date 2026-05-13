from __future__ import annotations
from .state import load_config, load_context
from .client import RemoteApiClient
from .errors import ConfigError, ContextError

def require_api_base_url() -> str:
    cfg = load_config()
    api = cfg.get("api_base_url")
    if not api:
        raise ConfigError("API base URL is not set. Run: agent-mobile config set-api <URL>")
    return api

def require_context() -> dict:
    ctx = load_context()
    required = ["owner_id", "pool_id", "provider", "provider_device_id"]
    missing = [k for k in required if not ctx.get(k)]
    if missing:
        raise ContextError(f"Context is incomplete. Missing: {', '.join(missing)}. Run: agent-mobile use ...")
    return ctx

def build_client() -> RemoteApiClient:
    cfg = load_config()
    api = require_api_base_url()
    return RemoteApiClient(api, auth_token=cfg.get("auth_token", ""))
