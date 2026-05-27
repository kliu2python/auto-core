import json
import base64
import asyncio
import inspect
import logging
import time
import re
import os
from pathlib import Path
from typing import Any, Callable, Dict, Optional
from app.engine.soar.core.driver.base import BaseDriver
from app.engine.docker_executor import DockerManager
from app.core.config import REPORTS_DIR

logger = logging.getLogger("PlaywrightDriver")
logger.setLevel(logging.INFO)

class PlaywrightDriver(BaseDriver):
    def __init__(self, task_id: str, on_step: Optional[Callable] = None):
        self.task_id = task_id
        self._session_id = f"docker-{task_id}"
        self.on_step = on_step
        self.timeline = []
        self.start_ts = time.time()
        self.credentials = {}
        self.report_dir = REPORTS_DIR / task_id
        self.action_counter = 0
        self._lock = asyncio.Lock()
        self.current_lego = None

    @property
    def session_id(self) -> str: return self._session_id

    def reset_timer(self):
        self.start_ts = time.time()
        self.timeline = []

    def _has_local_page(self) -> bool:
        return getattr(self, "page", None) is not None

    async def _maybe_await(self, value):
        if inspect.isawaitable(value):
            return await value
        return value

    async def _local_locator(self, locator: str):
        last_error = None
        for candidate in [part.strip() for part in str(locator).split(",") if part.strip()]:
            try:
                loc = self.page.locator(candidate).first
                await self._maybe_await(loc.wait_for(state="attached", timeout=5000))
                return loc
            except Exception as e:
                last_error = e
        raise last_error or RuntimeError(f"Unable to resolve locator: {locator}")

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

    async def _resolve_locator(self, locator: str) -> str:
        loc_str = str(locator)
        if not loc_str.startswith("@e"): return loc_str
        ref = loc_str[1:] if loc_str.startswith("@") else loc_str
        try:
            script = f"""
            (function() {{
                const el = document.querySelector('[data-agent-ref="{ref}"]') || 
                           document.querySelector('[data-agent-id="{ref}"]');
                if (!el) return null;
                return JSON.stringify({{
                    tag: el.tagName.toLowerCase(),
                    id: el.id && !el.id.includes('ember') ? el.id : null,
                    name: el.getAttribute('name'),
                    placeholder: el.getAttribute('placeholder'),
                    text: (el.innerText || el.value || "").trim().substring(0, 30)
                }});
            }})()
            """
            res = await self.execute_script(script)
            if not res or res == "null": return loc_str
            info = json.loads(res)
            if info['id']: return f"#{info['id']}"
            if info['placeholder']: return f"input[placeholder=\"{info['placeholder']}\"]"
            if info['name']: return f"{info['tag']}[name=\"{info['name']}\"]"
            if info['text']:
                clean_txt = info['text'].replace('"', "'")
                return f"{info['tag']}:has-text(\"{clean_txt}\")"
            return info['tag']
        except: return loc_str

    async def run_cmd(self, cmd: str) -> str:
        async with self._lock:
            # Use session-isolated commands to avoid daemon conflicts
            res = DockerManager.run_command(self.task_id, f"agent-browser --session {self._session_id} {cmd}")
            if "Error:" in res or "✗" in res: raise RuntimeError(f"Browser action failed: {res}")
            if isinstance(res, str):
                res = res.strip()
                while (res.startswith('"') and res.endswith('"')) or (res.startswith("'") and res.endswith("'")):
                    res = res[1:-1].strip()
                res = res.replace('\\"', '"').replace('\\\\', '\\')
            return res

    async def _push_live_update(self, action: str, extra: Optional[Dict[str, Any]] = None):
        self.action_counter += 1
        try:
            img_bytes = await self.get_screenshot()
            if not img_bytes: return
            # 1. Save numbered snapshot
            (self.report_dir / f"live_{self.action_counter}.png").write_bytes(img_bytes)
            
            # 2. Prepare payload
            payload = {
                "task_id": self.task_id,
                "status": "running",
                "action": action,
                "screenshot": base64.b64encode(img_bytes).decode('utf-8')
            }
            
            # Auto-populate if in lego context
            if self.current_lego:
                payload["plan_step_desc"] = f"Executing pre-designed block: {self.current_lego}"
                payload["is_internal"] = True

            if extra:
                payload.update(extra)

            # 3. Push to UI
            if self.on_step:
                await self.on_step(payload)
        except: pass

    async def click(self, locator: str, extra: Optional[Dict[str, Any]] = None) -> None:
        start_ts = time.time()
        resolved = await self._resolve_locator(locator)
        if self._has_local_page():
            loc = await self._local_locator(resolved)
            await self._maybe_await(loc.click(timeout=10000))
        else:
            await self.run_cmd(f"click {locator} --wait 500")
        self._log_action("click", {"locator": resolved, "original_ref": str(locator)}, start_ts=start_ts)
        await self._push_live_update(f"Clicked {resolved}", extra=extra)

    def _resolve_text(self, text: str) -> str:
        if not isinstance(text, str): return text
        # Simple resolution for vault credentials
        res = text
        # Support both legacy ${VAR} and new {{var}} formats
        if "{{username}}" in res: res = res.replace("{{username}}", str(self.credentials.get("u") or ""))
        if "${USERNAME}" in res: res = res.replace("${USERNAME}", str(self.credentials.get("u") or ""))
        if "{{password}}" in res: res = res.replace("{{password}}", str(self.credentials.get("p") or ""))
        if "${PASSWORD}" in res: res = res.replace("${PASSWORD}", str(self.credentials.get("p") or ""))
        if "{{email}}" in res: res = res.replace("{{email}}", str(self.credentials.get("eu") or ""))
        return res

    async def type(self, locator: str, text: str, clear: bool = True, extra: Optional[Dict[str, Any]] = None) -> None:
        start_ts = time.time()
        resolved_text = self._resolve_text(text)
        resolved_loc = await self._resolve_locator(locator)
        # Use escaped text for shell command
        safe_text = resolved_text.replace('"', '\\"')
        if self._has_local_page():
            loc = await self._local_locator(resolved_loc)
            await self._maybe_await(loc.fill(resolved_text, timeout=10000))
        else:
            await self.run_cmd(f"fill {locator} \"{safe_text}\"")
        self._log_action("type", {"locator": resolved_loc, "text": resolved_text, "original_ref": str(locator)}, start_ts=start_ts)
        await self._push_live_update(f"Typed in {resolved_loc}", extra=extra)

    async def navigate(self, url: str, extra: Optional[Dict[str, Any]] = None) -> None:
        start_ts = time.time()
        if self._has_local_page():
            await self._maybe_await(self.page.set_viewport_size({"width": 1920, "height": 1080}))
            await self._maybe_await(self.page.goto(url, wait_until="domcontentloaded", timeout=30000))
        else:
            # Set larger viewport to see more elements
            await self.run_cmd("set viewport 1920 1080")
            await self.run_cmd(f"open \"{url}\" --ignore-https-errors")
        self._log_action("navigate", {"url": url}, start_ts=start_ts)
        await asyncio.sleep(2)
        await self._push_live_update(f"Navigated to {url}", extra=extra)

    async def scroll_to(self, direction: str, extra: Optional[Dict[str, Any]] = None) -> None:
        if self._has_local_page():
            delta = 500 if direction in ("down", "right") else -500
            if direction in ("left", "right"):
                await self._maybe_await(self.page.mouse.wheel(delta, 0))
            else:
                await self._maybe_await(self.page.mouse.wheel(0, delta))
        else:
            await self.run_cmd(f"scroll {direction} 500")
        self._log_action("scroll", {"direction": direction})
        await self._push_live_update(f"Scrolled {direction}", extra=extra)

    async def scroll_into_view(self, locator: str, extra: Optional[Dict[str, Any]] = None) -> None:
        resolved = await self._resolve_locator(locator)
        if self._has_local_page():
            loc = await self._local_locator(resolved)
            await self._maybe_await(loc.scroll_into_view_if_needed(timeout=10000))
        else:
            await self.run_cmd(f"scrollintoview {locator}")
        self._log_action("scroll_into_view", {"locator": resolved, "original_ref": str(locator)})
        await self._push_live_update(f"Scrolled {resolved} into view", extra=extra)

    async def find(self, locator: str, timeout: int = 10) -> Any:
        if self._has_local_page():
            return await self.is_visible(locator, timeout=timeout)
        res = await self.run_cmd(f"get box {locator} --json")
        try: return json.loads(res).get("success", False)
        except: return False

    async def find_by_text(self, text: str, exact: bool = True, timeout: int = 10) -> Any:
        return await self.find(f"text='{text}'" if exact else f"text*='{text}'")

    async def is_visible(self, locator: str, timeout: Optional[int] = None) -> bool:
        if self._has_local_page():
            deadline = time.time() + (timeout or 10)
            while time.time() < deadline:
                for candidate in [part.strip() for part in str(locator).split(",") if part.strip()]:
                    try:
                        visible = await self._maybe_await(
                            self.page.locator(candidate).first.is_visible(timeout=500)
                        )
                        if visible:
                            return True
                    except Exception:
                        pass
                await asyncio.sleep(0.1)
            return False
        res = await self.run_cmd(f"get box {locator} --json")
        try: return json.loads(res).get("success", False)
        except: return False

    async def get_text(self, locator: str) -> str:
        if self._has_local_page():
            loc = await self._local_locator(locator)
            return await self._maybe_await(loc.inner_text(timeout=10000))
        return await self.run_cmd(f"get text {locator}")

    async def get_attribute(self, locator: str, attr: str) -> str:
        if self._has_local_page():
            loc = await self._local_locator(locator)
            return await self._maybe_await(loc.get_attribute(attr, timeout=10000)) or ""
        return await self.run_cmd(f"get attr {locator} {attr}")

    async def execute_script(self, script: str, *args: Any) -> Any:
        if self._has_local_page():
            return await self._maybe_await(self.page.evaluate(script, *args))
        b64 = base64.b64encode(script.encode('utf-8')).decode('utf-8')
        return await self.run_cmd(f"eval -b {b64}")

    async def get_url(self) -> str:
        res = await self.execute_script("window.location.href")
        return res.strip() if res else ""

    async def refresh(self) -> None: await self.execute_script("window.location.reload()")
    async def back(self) -> None: await self.execute_script("window.history.back()")
    async def get_viewport_size(self) -> Dict[str, int]:
        res = await self.execute_script("JSON.stringify({width: window.innerWidth, height: window.innerHeight})")
        try: return json.loads(res)
        except: return {"width": 1280, "height": 800}

    async def wait_until(self, pr: Callable, timeout: int = None) -> bool:
        st = time.time()
        to = (timeout or 10000) / 1000
        while time.time() - st < to:
            if await asyncio.to_thread(pr): return True
            await asyncio.sleep(0.5)
        return False

    async def fetch_otp(self) -> str:
        from app.engine.tools.otp_fetcher import fetch_otp_from_email
        e = self.credentials.get("eu")
        p = self.credentials.get("ep")
        s = self.credentials.get("pop3")
        return await fetch_otp_from_email(e, p, s) if e and p else ""

    async def get_screenshot(self) -> bytes:
        """Robust screenshot capture with docker-cp for reliable DooD retrieval."""
        if self._has_local_page():
            return await self._maybe_await(self.page.screenshot(full_page=False))

        mnt_path = f"/app/reports/{self.task_id}/last_snap.png"
        host_snap = self.report_dir / "last_snap.png"
        
        # 1. Trigger agent-browser screenshot inside container
        await self.run_cmd(f"screenshot \"{mnt_path}\"")
        
        # 2. Wait for agent-browser to finish writing inside the container
        # Even with docker cp, we want to ensure the file exists and is stable inside
        last_size = -1
        for i in range(20): # Max 2 seconds
            try:
                # Use docker exec to check size inside the container
                size_str = DockerManager.run_command(self.task_id, f"stat -c %s {mnt_path}")
                current_size = int(size_str.strip())
                if current_size > 1000 and current_size == last_size:
                    # Size is stable, pull it
                    DockerManager.get_file_from_container(self.task_id, mnt_path, host_snap)
                    data = host_snap.read_bytes()
                    if data.startswith(b"\x89PNG"):
                        return data
                last_size = current_size
            except: pass
            await asyncio.sleep(0.1)
            
        # 3. Final attempt with direct pull if loop finished
        try:
            DockerManager.get_file_from_container(self.task_id, mnt_path, host_snap)
            data = host_snap.read_bytes()
            if data.startswith(b"\x89PNG"):
                return data
        except: pass

        err_msg = f"[{self.task_id}] Failed to pull valid screenshot from container {mnt_path}"
        logger.error(err_msg)
        raise RuntimeError(err_msg)

    async def switch_to_frame(self, locator: Optional[str] = None) -> None: pass
    async def switch_to_window(self, handle: str) -> None: pass
    async def wait_for_condition(self, cond: Any, timeout: int = None) -> Any: pass
    async def shadow_click(self, host: str, inner: str) -> None: pass
    def quit(self) -> None: DockerManager.stop_container(self.task_id)
