import json
import base64
import asyncio
import logging
import time
import shlex
import re
from pathlib import Path
from typing import Any, Callable, Dict, Optional, List

from app.engine.soar.core.driver.base import BaseDriver
from app.engine.docker_executor import DockerManager
from app.core.config import REPORTS_DIR

logger = logging.getLogger("MobileCLIDriver")
logger.setLevel(logging.INFO)

class MobileCLIDriver(BaseDriver):
    def __init__(self, task_id: str, on_step: Optional[Callable] = None):
        self.task_id = task_id
        self._session_id = f"mobile-cli-{task_id}"
        self.on_step = on_step
        self.timeline = []
        self.start_ts = time.time()
        self.report_dir = REPORTS_DIR / task_id
        self.action_counter = 0
        self._lock = asyncio.Lock()
        self.current_lego = None
        self._claimed = False

    @property
    def session_id(self) -> str: return self._session_id

    async def run_cmd(self, cmd: str) -> str:
        async with self._lock:
            exit_code, res = DockerManager.run_command_ex(self.task_id, f"agent-mobile {cmd}")
            # Track execution logs in the centralized log center
            logger.info(f"[MobileCLI:{self.task_id}] Command: {cmd}")
            for line in res.splitlines():
                if line.strip():
                    logger.info(f"[MobileCLI:{self.task_id}] Output: {line.strip()}")

            # The CLI might return error messages that we need to catch
            if exit_code not in (None, 0) or "Error:" in res or "✗" in res or "exception" in res.lower():
                raise RuntimeError(f"Mobile CLI action failed: {res}")
            return res.strip()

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

    async def connect(self, platform_config: Dict[str, Any]):
        """Initializes the agent-mobile CLI configuration and connection."""
        logger.info(f"Initializing MobileCLIDriver for task {self.task_id}...")
        
        # agent-mobile auto-discovers pool/provider/appium settings from the selected device.
        device_id = platform_config.get("device_id") or platform_config.get("udid")
        if not device_id:
            raise RuntimeError("Mobile device ID/UDID is required before selecting an agent-mobile context.")
        await self.run_cmd(f"use {device_id}")
        await self.run_cmd("claim")
        self._claimed = True
        
        # 4. Optional App Installation
        local_app = platform_config.get("local_app_path")
        if local_app:
            logger.info(f"Installing app from {local_app}...")
            try:
                await self.run_cmd(f"install {local_app}")
            except Exception as e:
                logger.error(f"Installation failed: {e}")
                # We don't necessarily want to crash if it's already installed or other minor issues
        
        logger.info("Mobile CLI environment ready.")

    async def start_recording(self) -> None:
        """Start agent-mobile screen recording for this task."""
        await self.run_cmd("record start")
        logger.info(f"[MobileCLI:{self.task_id}] Screen recording started")

    async def stop_recording(self) -> Optional[Path]:
        """Stop recording and keep the downloaded mp4 in the mounted report dir."""
        report_mount = f"/app/reports/{self.task_id}"
        raw_container_path = f"{report_mount}/recording.mp4"
        final_host_path = self.report_dir / "execution.mp4"

        async with self._lock:
            cmd = f"cd {shlex.quote(report_mount)} && agent-mobile record stop"
            exit_code, res = DockerManager.run_command_ex(self.task_id, cmd)
            logger.info(f"[MobileCLI:{self.task_id}] Command: record stop")
            for line in res.splitlines():
                if line.strip():
                    logger.info(f"[MobileCLI:{self.task_id}] Output: {line.strip()}")

            if exit_code not in (None, 0) or "Error:" in res or "✗" in res or "exception" in res.lower():
                raise RuntimeError(f"Mobile recording stop failed: {res}")

            final_container_path = f"{report_mount}/execution.mp4"
            temp_container_path = f"{report_mount}/execution.browser.mp4"
            DockerManager.run_command(
                self.task_id,
                " && ".join([
                    f"test -f {shlex.quote(raw_container_path)}",
                    (
                        "(ffmpeg -y "
                        f"-i {shlex.quote(raw_container_path)} "
                        "-c:v libx264 -pix_fmt yuv420p -movflags +faststart -an "
                        f"{shlex.quote(temp_container_path)} "
                        f"&& mv -f {shlex.quote(temp_container_path)} {shlex.quote(final_container_path)} "
                        f"&& rm -f {shlex.quote(raw_container_path)}) "
                        f"|| mv -f {shlex.quote(raw_container_path)} {shlex.quote(final_container_path)}"
                    ),
                ])
            )

        if final_host_path.exists():
            logger.info(f"[MobileCLI:{self.task_id}] Screen recording saved to {final_host_path}")
            return final_host_path

        logger.warning(f"[MobileCLI:{self.task_id}] Recording stop completed but execution.mp4 was not found")
        return None

    async def navigate(self, app_package_or_url: str, extra: Optional[Dict[str, Any]] = None) -> None:
        # agent-mobile doesn't have a direct 'open app' yet, but snapshot usually triggers session
        # We can also use deep links if it's a URL
        await self.run_cmd("snapshot")
        self._log_action("navigate", {"target": app_package_or_url})
        await self._push_live_update(f"Session started for {app_package_or_url}", extra=extra)

    async def activate_app(self, bundle_id: str) -> None:
        await self.run_cmd(f"activate {shlex.quote(bundle_id)}")
        self._log_action("activate_app", {"bundle_id": bundle_id})
        await self._push_live_update(f"Activated {bundle_id}")

    async def start_app(self, app_name_or_bundle_id: str, extra: Optional[Dict[str, Any]] = None) -> None:
        """Start an app by bundle id when possible, otherwise tap its visible home-screen icon."""
        target = (app_name_or_bundle_id or "").strip()
        if not target:
            raise RuntimeError("start_app requires an app name or bundle id")

        if "." in target and " " not in target:
            await self.activate_app(target)
            return

        snapshot = await self.get_snapshot()
        ref = self._find_snapshot_ref_by_label(snapshot, target)
        locator = ref or shlex.quote(target)
        start_ts = time.time()
        await self.run_cmd(f"tap {locator}")
        self._log_action("start_app", {"app": target, "locator": locator}, start_ts=start_ts)
        await self._push_live_update(f"Started {target}", extra=extra)

    def _find_snapshot_ref_by_label(self, snapshot: str, label: str) -> Optional[str]:
        label_norm = label.casefold()
        for line in snapshot.splitlines():
            if label_norm in line.casefold():
                match = re.search(r"@e\d+", line)
                if match:
                    return match.group(0)
        return None

    async def terminate_app(self, bundle_id: str) -> None:
        await self.run_cmd(f"terminate {shlex.quote(bundle_id)}")
        self._log_action("terminate_app", {"bundle_id": bundle_id})

    async def remove_app(self, bundle_id: str) -> None:
        await self.run_cmd(f"remove {shlex.quote(bundle_id)}")
        self._log_action("remove_app", {"bundle_id": bundle_id})

    async def install_app(self, app_path: str) -> None:
        await self.run_cmd(f"install {shlex.quote(app_path)}")
        self._log_action("install_app", {"app_path": app_path})
        await self._push_live_update(f"Installed {app_path}")

    async def click(self, locator: str, extra: Optional[Dict[str, Any]] = None) -> None:
        start_ts = time.time()
        await self.run_cmd(f"tap {locator}")
        self._log_action("click", {"locator": locator}, start_ts=start_ts)
        await self._push_live_update(f"Tapped {locator}", extra=extra)

    async def type(self, locator: str, text: str, clear: bool = True, extra: Optional[Dict[str, Any]] = None) -> None:
        start_ts = time.time()
        flag = "--clear-first" if clear else ""
        safe_text = text.replace('"', '\\"')
        await self.run_cmd(f"type {locator} \"{safe_text}\" {flag}")
        self._log_action("type", {"locator": locator, "text": text}, start_ts=start_ts)
        await self._push_live_update(f"Typed in {locator}", extra=extra)

    async def scroll_to(self, direction: str, extra: Optional[Dict[str, Any]] = None) -> None:
        await self.run_cmd(f"scroll --direction {direction}")
        self._log_action("scroll", {"direction": direction})
        await self._push_live_update(f"Scrolled {direction}", extra=extra)

    async def get_snapshot(self) -> str:
        """Returns the accessibility tree snapshot."""
        # agent-mobile snapshot returns a readable text format by default
        return await self.run_cmd("snapshot")

    async def get_screenshot(self) -> bytes:
        mnt_path = f"/app/reports/{self.task_id}/mobile_snap.png"
        host_snap = self.report_dir / "mobile_snap.png"
        
        await self.run_cmd(f"screenshot --out \"{mnt_path}\"")
        
        # Ensure file exists and is pulled
        if host_snap.exists():
            return host_snap.read_bytes()
            
        # Fallback to direct container pull if mount is slow
        try:
            DockerManager.get_file_from_container(self.task_id, mnt_path, host_snap)
            return host_snap.read_bytes()
        except:
            return b""

    # BaseDriver interface implementations
    async def find(self, locator: str, timeout: int = 10) -> Any:
        # agent-mobile show ref will fail if not found
        try:
            await self.run_cmd(f"show {locator}")
            return True
        except:
            return False

    async def find_by_text(self, text: str, exact: bool = True, timeout: int = 10) -> Any:
        # Not directly supported via CLI show, but we can check snapshot
        snap = await self.get_snapshot()
        return text in snap

    async def is_visible(self, locator: str, timeout: Optional[int] = None) -> bool:
        return await self.find(locator)

    async def get_text(self, locator: str) -> str:
        res = await self.run_cmd(f"show {locator} --json")
        try:
            data = json.loads(res)
            return data.get("text") or data.get("label") or ""
        except:
            return ""

    async def get_attribute(self, locator: str, attr: str) -> str:
        res = await self.run_cmd(f"show {locator} --json")
        try:
            data = json.loads(res)
            return str(data.get(attr, ""))
        except:
            return ""

    async def execute_script(self, script: str, *args: Any) -> Any: pass
    async def get_url(self) -> str: return "mobile-app"
    async def refresh(self) -> None: await self.run_cmd("snapshot")
    async def back(self) -> None: pass
    async def get_viewport_size(self) -> Dict[str, int]: return {"width": 1080, "height": 1920}

    async def wait_until(self, pr: Callable, timeout: int = None) -> bool:
        st = time.time()
        to = (timeout or 10000) / 1000
        while time.time() - st < to:
            if await asyncio.to_thread(pr): return True
            await asyncio.sleep(0.5)
        return False

    def quit(self) -> None:
        if self._claimed:
            try:
                DockerManager.run_command(self.task_id, "agent-mobile release")
            except Exception as e:
                logger.warning(f"[MobileCLI:{self.task_id}] Failed to release agent-mobile claim: {e}")
            self._claimed = False
        self._session_terminated = True
        DockerManager.stop_container(self.task_id)

    # Stubs
    async def switch_to_frame(self, locator: Optional[str] = None) -> None: pass
    async def switch_to_window(self, handle: str) -> None: pass
    async def wait_for_condition(self, cond: Any, timeout: int = None) -> Any: pass
    async def shadow_click(self, host: str, inner: str) -> None: pass
    async def scroll_into_view(self, locator: str, extra: Optional[Dict[str, Any]] = None) -> None:
        await self.run_cmd(f"scroll --direction down") # Simplified
