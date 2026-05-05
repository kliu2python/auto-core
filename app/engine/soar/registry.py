import importlib
import inspect
import logging
import os
import sys
from typing import Any, Dict, List, Type
from pydantic import BaseModel
from app.engine.soar.core.driver.base import BaseDriver

logger = logging.getLogger("Registry")

class Registry:
    """
    Central registry for all available Lego blocks (Services).
    Dynamically discovers and routes execution.
    Supports hot-reloading of services.
    """
    _instance = None
    _services = {} # {service_name: service_class}
    _actions = {}  # {full_action_name: {class: cls, method: method_name, schema: pydantic_cls}}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Registry, cls).__new__(cls)
            cls._instance._discover()
        return cls._instance

    def reload(self):
        """Clears current registration and re-scans the services directory."""
        logger.info("Hot-reloading Lego Registry...")
        self._services = {}
        self._actions = {}
        self._discover()

    def _discover(self):
        # Dynamically load all services in app/engine/soar/services/
        services_dir = os.path.join(os.path.dirname(__file__), "services")
        if not os.path.exists(services_dir):
            os.makedirs(services_dir, exist_ok=True)
            
        for filename in os.listdir(services_dir):
            if filename.endswith(".py") and filename != "__init__.py":
                module_name = filename[:-3]
                full_module_path = f"app.engine.soar.services.{module_name}"
                try:
                    # If already loaded, reload it to pick up changes
                    if full_module_path in sys.modules:
                        module = importlib.reload(sys.modules[full_module_path])
                    else:
                        module = importlib.import_module(full_module_path)
                    
                    for name, cls in inspect.getmembers(module, inspect.isclass):
                        if name.endswith("Service"):
                            service_key = module_name
                            self._services[service_key] = cls
                            
                            # Register methods
                            for m_name, m_func in inspect.getmembers(cls, inspect.iscoroutinefunction):
                                if not m_name.startswith("_"):
                                    full_name = f"{service_key}.{m_name}"
                                    # Extract Pydantic schema if present in type hints
                                    sig = inspect.signature(m_func)
                                    schema = None
                                    for param_name, param in sig.parameters.items():
                                        if param_name != "self" and inspect.isclass(param.annotation) and issubclass(param.annotation, BaseModel):
                                            schema = param.annotation
                                            break
                                    
                                    self._actions[full_name] = {
                                        "class": cls,
                                        "method": m_name,
                                        "schema": schema
                                    }
                except Exception as e:
                    logger.error(f"Failed to load service {module_name}: {str(e)}")
        logger.info(f"Registry discovered {len(self._actions)} actions across {len(self._services)} services.")

    async def execute(self, action_name: str, driver: BaseDriver, **params) -> Any:
        if action_name not in self._actions:
            # 1. Try one reload in case it was just added to files
            self.reload()
            
            # 2. If still not found, check Database for MetaTestCase
            if action_name not in self._actions:
                try:
                    from app.core.database import SessionLocal, MetaTestCase
                    db = SessionLocal()
                    meta = db.query(MetaTestCase).filter(MetaTestCase.name == action_name).first()
                    if meta and meta.steps_json:
                        # If it's a code-only block, we might need a different executor
                        # For now, let's log it. In a real system, we'd eval the code or run it as a subprocess.
                        logger.info(f"Executing database-defined Lego block: {action_name}")
                        # Example: exec(meta.steps_json) but we need to pass context
                        db.close()
                        return {"status": "success", "message": "Database block matched (Execution logic TBD)"}
                    db.close()
                except Exception as e:
                    logger.error(f"Database lookup failed for action {action_name}: {e}")

            if action_name not in self._actions:
                raise ValueError(f"Action '{action_name}' not found in registry.")
        
        action_meta = self._actions[action_name]
        cls = action_meta["class"]
        method_name = action_meta["method"]
        schema = action_meta["schema"]
        
        # Instantiate service with driver
        service_instance = cls(driver)
        method = getattr(service_instance, method_name)
        
        # Mark lego context in driver if supported (for timeline grouping)
        has_lego_context = hasattr(driver, "current_lego")
        prev_lego = None
        if has_lego_context:
            prev_lego = driver.current_lego
            driver.current_lego = action_name
            # Log the Lego block execution itself as a high-level step
            if hasattr(driver, "_log_action"):
                driver._log_action("lego", {"action": action_name, "params": params})

        try:
            # Validate params via schema if exists
            if schema:
                validated_params = schema(**params)
                return await method(validated_params)
            else:
                return await method(**params)
        finally:
            if has_lego_context:
                driver.current_lego = prev_lego

    def get_available_blocks(self) -> List[Dict[str, Any]]:
        blocks = []
        for name, meta in self._actions.items():
            schema = meta["schema"]
            params = {}
            if schema:
                params = schema.model_json_schema().get("properties", {})
            
            blocks.append({
                "action": name,
                "description": meta["class"].__doc__ or "",
                "parameters": params
            })
        return blocks

registry = Registry()
