import importlib
import inspect
import logging
import os
import sys
import re
from typing import Any, Dict, List, Type
from pydantic import BaseModel
from app.engine.soar.core.driver.base import BaseDriver

logger = logging.getLogger("Registry")

PLACEHOLDER_PATTERN = re.compile(r"^\{\{\s*([a-zA-Z0-9_.-]+)\s*\}\}$")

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
        params = self._resolve_placeholders(params, driver)
        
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

    def _resolve_placeholders(self, value: Any, driver: BaseDriver) -> Any:
        if isinstance(value, dict):
            return {k: self._resolve_placeholders(v, driver) for k, v in value.items()}
        if isinstance(value, list):
            return [self._resolve_placeholders(v, driver) for v in value]
        if not isinstance(value, str):
            return value

        match = PLACEHOLDER_PATTERN.match(value)
        if not match:
            return value

        key = match.group(1)
        resolved = self._resolve_placeholder_value(key, driver)
        return value if resolved is None else resolved

    def _resolve_placeholder_value(self, key: str, driver: BaseDriver) -> Any:
        platform_config = getattr(driver, "platform_config", None) or {}
        if isinstance(platform_config, str):
            try:
                import json

                platform_config = json.loads(platform_config)
            except Exception:
                platform_config = {}

        aliases = {
            "mobile.udid": ("udid", "device_id"),
            "udid": ("udid", "device_id"),
            "mobile.device_id": ("device_id", "udid"),
            "device_id": ("device_id", "udid"),
            "mobile.appium_url": ("appium_url", "server_url"),
            "appium_url": ("appium_url", "server_url"),
            "mobile.server_url": ("server_url", "appium_url"),
            "server_url": ("server_url", "appium_url"),
            "mobile.platform": ("platform",),
            "platform": ("platform",),
            "db.url": ("db_url", "connection_url"),
            "database.url": ("db_url", "connection_url"),
            "ftc.db_url": ("ftc_db_url", "fortitoken_cloud_db_url", "db_url"),
            "fortitoken_cloud.db_url": ("fortitoken_cloud_db_url", "ftc_db_url", "db_url"),
        }

        for candidate in aliases.get(key, (key,)):
            value = platform_config.get(candidate)
            if value:
                return value

        env_aliases = {
            "mobile.udid": "MOBILE_UDID",
            "udid": "MOBILE_UDID",
            "mobile.device_id": "MOBILE_UDID",
            "device_id": "MOBILE_UDID",
            "mobile.appium_url": "MOBILE_APPIUM_URL",
            "appium_url": "MOBILE_APPIUM_URL",
            "mobile.server_url": "MOBILE_APPIUM_URL",
            "server_url": "MOBILE_APPIUM_URL",
            "mobile.platform": "MOBILE_PLATFORM",
            "platform": "MOBILE_PLATFORM",
            "db.url": "DB_URL",
            "database.url": "DB_URL",
            "ftc.db_url": "FORTITOKEN_CLOUD_DB_URL",
            "fortitoken_cloud.db_url": "FORTITOKEN_CLOUD_DB_URL",
        }
        env_key = env_aliases.get(key)
        if env_key and os.getenv(env_key):
            return os.getenv(env_key)
        return None

registry = Registry()
