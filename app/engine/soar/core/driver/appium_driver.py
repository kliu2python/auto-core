import json
import base64
import asyncio
import logging
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Callable, Dict, Optional, List
from appium import webdriver
from appium.options.common import AppiumOptions
from app.engine.soar.core.driver.base import BaseDriver
from app.core.config import REPORTS_DIR

logger = logging.getLogger("AppiumDriver")
logger.setLevel(logging.INFO)

class AppiumDriver(BaseDriver):
    def __init__(self, task_id: str, capabilities: Dict[str, Any], executor_url: str, on_step: Optional[Callable] = None):
        self.task_id = task_id
        self._session_id = f"appium-{task_id}"
        self.on_step = on_step
        self.timeline = []
        self.start_ts = time.time()
        self.report_dir = REPORTS_DIR / task_id
        self.action_counter = 0
        self.current_lego = None
        
        # Appium specific
        self.executor_url = executor_url
        self.capabilities = capabilities
        self.driver: Optional[webdriver.Remote] = None
        self._lock = asyncio.Lock()

    async def connect(self):
        """Initializes the Appium session."""
        logger.info(f"Connecting to Appium at {self.executor_url}...")
        options = AppiumOptions().load_capabilities(self.capabilities)
        # webdriver.Remote is blocking, run in thread
        self.driver = await asyncio.to_thread(
            webdriver.Remote, 
            command_executor=self.executor_url, 
            options=options
        )
        logger.info(f"Appium session started: {self.driver.session_id}")

    @property
    def session_id(self) -> str: return self._session_id

    def _log_action(self, action: str, params: dict, start_ts: Optional[float] = None):
        ts = start_ts if start_ts is not None else time.time()
        elapsed = ts - self.start_ts
        self.timeline.append({
            "action": action,
            "params": {k: v for k, v in params.items()},
            "timestamp": round(max(0, elapsed), 2),
            "lego": self.current_lego
        })
        try: (self.report_dir / "execution_timeline.json").write_text(json.dumps(self.timeline, indent=2))
        except: pass

    async def _push_live_update(self, action: str, extra: Optional[Dict[str, Any]] = None):
        self.action_counter += 1
        try:
            img_bytes = await self.get_screenshot()
            if not img_bytes: return
            
            (self.report_dir / f"live_{self.action_counter}.png").write_bytes(img_bytes)
            
            payload = {
                "task_id": self.task_id,
                "status": "running",
                "action": action,
                "screenshot": base64.b64encode(img_bytes).decode('utf-8')
            }
            if self.current_lego:
                payload["plan_step_desc"] = f"Executing mobile block: {self.current_lego}"
                payload["is_internal"] = True

            if extra: payload.update(extra)
            if self.on_step: await self.on_step(payload)
        except Exception as e:
            logger.error(f"Live update failed: {e}")

    async def navigate(self, app_package_or_url: str, extra: Optional[Dict[str, Any]] = None) -> None:
        """For mobile, this can be opening an app or a deep link."""
        # If it looks like a URL, we might be in a browser or using a deep link
        if "://" in app_package_or_url:
            await asyncio.to_thread(self.driver.get, app_package_or_url)
        else:
            # Assume it's an app package to activate
            await asyncio.to_thread(self.driver.activate_app, app_package_or_url)
            
        self._log_action("navigate", {"target": app_package_or_url})
        await self._push_live_update(f"Opened {app_package_or_url}", extra=extra)

    async def activate_app(self, bundle_id: str) -> None:
        await asyncio.to_thread(self.driver.activate_app, bundle_id)
        self._log_action("activate_app", {"bundle_id": bundle_id})
        await self._push_live_update(f"Activated {bundle_id}")

    async def terminate_app(self, bundle_id: str) -> None:
        await asyncio.to_thread(self.driver.terminate_app, bundle_id)
        self._log_action("terminate_app", {"bundle_id": bundle_id})

    async def remove_app(self, bundle_id: str) -> None:
        await asyncio.to_thread(self.driver.remove_app, bundle_id)
        self._log_action("remove_app", {"bundle_id": bundle_id})

    async def install_app(self, app_path: str) -> None:
        await asyncio.to_thread(self.driver.install_app, app_path)
        self._log_action("install_app", {"app_path": app_path})
        await self._push_live_update(f"Installed {app_path}")

    async def click(self, locator: str, extra: Optional[Dict[str, Any]] = None) -> None:
        start_ts = time.time()
        el = await self.find(locator)
        if not el: raise RuntimeError(f"Element not found: {locator}")
        
        await asyncio.to_thread(el.click)
        self._log_action("click", {"locator": locator}, start_ts=start_ts)
        await self._push_live_update(f"Clicked {locator}", extra=extra)

    async def type(self, locator: str, text: str, clear: bool = True, extra: Optional[Dict[str, Any]] = None) -> None:
        start_ts = time.time()
        el = await self.find(locator)
        if not el: raise RuntimeError(f"Element not found: {locator}")
        
        if clear: await asyncio.to_thread(el.clear)
        await asyncio.to_thread(el.send_keys, text)
        
        self._log_action("type", {"locator": locator, "text": text}, start_ts=start_ts)
        await self._push_live_update(f"Typed in {locator}", extra=extra)

    async def find(self, locator: str, timeout: int = 10) -> Any:
        """Generic finder supporting Accessibility ID, XPath, and ID."""
        # Simple heuristic for locator type
        try:
            if locator.startswith("//") or locator.startswith("(/"):
                return await asyncio.to_thread(self.driver.find_element, "xpath", locator)
            elif ":" in locator and "/" not in locator:
                # Likely resource-id like 'com.example:id/button'
                return await asyncio.to_thread(self.driver.find_element, "id", locator)
            else:
                # Default to accessibility id
                return await asyncio.to_thread(self.driver.find_element, "accessibility id", locator)
        except:
            return None

    async def get_screenshot(self) -> bytes:
        if not self.driver: return b""
        base64_data = await asyncio.to_thread(self.driver.get_screenshot_as_base64)
        return base64.b64decode(base64_data)

    async def get_snapshot(self) -> str:
        """
        Returns a compact, AI-friendly representation of the mobile screen.
        Parses XML page source and generates @eN references.
        """
        xml_source = await asyncio.to_thread(self.driver.page_source)
        root = ET.fromstring(xml_source)
        
        elements = []
        counter = 1
        
        # Recursive parser to flatten the tree for the AI
        def parse_node(node, depth=0):
            nonlocal counter
            # Interesting elements for interaction
            is_clickable = node.get("clickable") == "true" or node.get("enabled") == "true"
            has_text = node.get("text") or node.get("content-desc")
            
            if is_clickable or has_text:
                ref = f"@e{counter}"
                counter += 1
                
                info = {
                    "ref": ref,
                    "type": node.tag.split('.')[-1],
                    "text": node.get("text") or node.get("content-desc") or "",
                    "id": node.get("resource-id", "").split('/')[-1],
                    "clickable": node.get("clickable") == "true"
                }
                elements.append(info)
                
            for child in node:
                parse_node(child, depth + 1)

        parse_node(root)
        
        # Generate compact text report for LLM
        lines = []
        for e in elements:
            parts = [f"- {e['type']} {e['ref']}"]
            if e['text']: parts.append(f"\"{e['text']}\"")
            if e['id']: parts.append(f"id={e['id']}")
            if e['clickable']: parts.append("[clickable]")
            lines.append("  " + " ".join(parts))
            
        return "\n".join(lines)

    # Implement other BaseDriver methods as stubs or via Appium equivalents
    async def find_by_text(self, text: str, exact: bool = True, timeout: int = 10) -> Any:
        xpath = f"//*[contains(@text, '{text}') or contains(@content-desc, '{text}')]"
        if exact:
            xpath = f"//*[@text='{text}' or @content-desc='{text}']"
        return await self.find(xpath, timeout)

    async def is_visible(self, locator: str, timeout: Optional[int] = None) -> bool:
        el = await self.find(locator)
        return el.is_displayed() if el else False

    async def get_text(self, locator: str) -> str:
        el = await self.find(locator)
        return el.text if el else ""

    async def get_attribute(self, locator: str, attr: str) -> str:
        el = await self.find(locator)
        return el.get_attribute(attr) if el else ""

    async def execute_script(self, script: str, *args: Any) -> Any:
        return await asyncio.to_thread(self.driver.execute_script, script, *args)

    async def get_url(self) -> str: return "mobile-app"
    async def refresh(self) -> None: pass
    async def back(self) -> None: await asyncio.to_thread(self.driver.back)
    async def get_viewport_size(self) -> Dict[str, int]:
        size = self.driver.get_window_size()
        return {"width": size['width'], "height": size['height']}

    async def wait_until(self, pr: Callable, timeout: int = None) -> bool:
        st = time.time()
        to = (timeout or 10000) / 1000
        while time.time() - st < to:
            if await asyncio.to_thread(pr): return True
            await asyncio.sleep(0.5)
        return False

    def quit(self) -> None:
        if self.driver:
            try: self.driver.quit()
            except: pass
            self.driver = None
        self._session_terminated = True

    # Stubs for web-only features
    async def switch_to_frame(self, locator: Optional[str] = None) -> None: pass
    async def switch_to_window(self, handle: str) -> None: pass
    async def wait_for_condition(self, cond: Any, timeout: int = None) -> Any: pass
    async def shadow_click(self, host: str, inner: str) -> None: pass
