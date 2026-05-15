from typing import List, Optional, Callable, Any
from functools import wraps

# In-memory storage for decorator-based registration during scan
_pending_registrations = []

def meta_testcase(
    name: str,
    type: str = "action",
    tags: List[str] = [],
    prereq: Optional[str] = None,
    group_id: int = 1
):
    """
    Decorator to register a test case at the code level.
    Metadata is extracted by a sync script and stored in the database.
    """
    def decorator(func: Callable):
        # Store metadata in a way that can be discovered by the scanner
        metadata = {
            "name": name,
            "type": type,
            "tags": ",".join(tags) if isinstance(tags, list) else tags,
            "prereq": prereq,
            "group_id": group_id,
            "func_name": func.__name__,
            "module_path": func.__module__
        }
        _pending_registrations.append(metadata)
        
        @wraps(func)
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        return wrapper
    return decorator

def get_pending_registrations():
    global _pending_registrations
    return _pending_registrations

def clear_pending_registrations():
    global _pending_registrations
    _pending_registrations = []
