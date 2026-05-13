from __future__ import annotations

class AgentMobileError(Exception):
    pass

class ConfigError(AgentMobileError):
    pass

class ContextError(AgentMobileError):
    pass

class RemoteApiError(AgentMobileError):
    pass

class SnapshotError(AgentMobileError):
    pass
