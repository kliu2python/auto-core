import logging
import time
import uuid
from contextvars import ContextVar
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

# Define context variables
trace_id_var: ContextVar[str] = ContextVar("trace_id", default="N/A")
task_id_var: ContextVar[str] = ContextVar("task_id", default="SYSTEM")

class TracingFormatter(logging.Formatter):
    def format(self, record):
        record.trace_id = trace_id_var.get()
        record.task_id = task_id_var.get()
        # Automatically extract file name and method name
        record.location = f"{record.filename}:{record.lineno}/{record.funcName}"
        return super().format(record)

class DatabaseHandler(logging.Handler):
    def emit(self, record):
        from app.core.database import SessionLocal, AuditLog
        try:
            msg = self.format(record)
            task_id = task_id_var.get()
            if task_id == "SYSTEM" or task_id == "N/A": task_id = None
            
            # Simple mapping for modules
            module = record.name
            if "supervisor" in module.lower(): module = "Supervisor"
            elif "thinker" in module.lower(): module = "Thinker"
            elif "planner" in module.lower(): module = "Planner"
            
            log_entry = AuditLog(
                task_id=task_id,
                level=record.levelname,
                module=module,
                message=record.getMessage()
            )
            db = SessionLocal()
            db.add(log_entry)
            db.commit()
            db.close()
        except Exception:
            pass # Never crash the app due to logging failure

def setup_logging():
    log_format = "[%(asctime)s] [%(levelname)s] [%(location)s] [Trace:%(trace_id)s] [Task:%(task_id)s] %(message)s"
    
    # Get root Logger
    handler = logging.StreamHandler()
    handler.setFormatter(TracingFormatter(log_format))
    
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)
    # Remove old Handlers
    for h in root_logger.handlers[:]:
        root_logger.removeHandler(h)
    root_logger.addHandler(handler)

    # Add DB Handler for persistent searchable logs
    db_handler = DatabaseHandler()
    db_handler.setLevel(logging.INFO) # Record all info for better debug
    root_logger.addHandler(db_handler)

    # Adjustments for specific libraries
    logging.getLogger("uvicorn.access").handlers = [handler]
    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)

class TracingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # 1. Generate Trace ID
        trace_id = str(uuid.uuid4().hex[:8])
        token = trace_id_var.set(trace_id)
        
        # 2. Attempt to extract Task ID from path
        path_parts = request.url.path.split("/")
        task_id = "N/A"
        for i, part in enumerate(path_parts):
            if part == "tasks" and i + 1 < len(path_parts):
                task_id = path_parts[i+1]
                break
        task_token = task_id_var.set(task_id)
        
        start_time = time.time()
        
        # 3. Log request start
        logging.info(f"API_START: {request.method} {request.url.path}")
        
        try:
            response = await call_next(request)
            duration = (time.time() - start_time) * 1000
            
            # 4. Log request end and duration
            logging.info(f"API_END: {request.method} {request.url.path} | Status: {response.status_code} | Latency: {duration:.2f}ms")
            
            # Return Trace ID to frontend for alignment
            response.headers["X-Trace-ID"] = trace_id
            return response
        finally:
            # Clean up context to prevent memory leaks
            trace_id_var.reset(token)
            task_id_var.reset(task_token)
