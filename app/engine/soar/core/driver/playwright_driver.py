import json
import base64
import asyncio
import logging
from typing import Any, Callable, Dict, Optional
from app.engine.soar.core.driver.base import BaseDriver
from app.engine.docker_executor import DockerManager

logger = logging.getLogger("PlaywrightDriver")
logger.setLevel(logging.INFO)

class PlaywrightDriver(BaseDriver):
    """
    Adapter for agent-browser CLI running in Docker.
    Implements BaseDriver for SOAR compatibility.
    """

    def __init__(self, task_id: str):
        self.task_id = task_id
        self._session_id = f"docker-{task_id}"

    @property
    def session_id(self) -> str:
        return self._session_id

    async def run_cmd(self, cmd: str) -> str:
        # Helper to run agent-browser commands via DockerManager
        return DockerManager.run_command(self.task_id, f"agent-browser {cmd}")

    async def find(self, locator: str, timeout: int = 10) -> Any:
        # agent-browser doesn't return a handle, but we can verify existence
        res = await self.run_cmd(f"get box {locator} --json")
        data = json.loads(res)
        return data.get("success", False)

    async def find_by_text(self, text: str, exact: bool = True, timeout: int = 10) -> Any:
        # Simplified: Use text selector if supported or fallback to a heuristic
        return await self.find(f"text='{text}'" if exact else f"text*='{text}'")

    async def click(self, locator: str) -> None:
        await self.run_cmd(f"click {locator} --wait 500")

    async def scroll_to(self, locator: str, to_top: bool = True) -> None:
        # Basic scroll until visible
        await self.run_cmd(f"scroll down 500") # Simplified

    async def shadow_click(self, host_selector: str, inner_css: str) -> None:
        # agent-browser handles shadow DOM via evaluation or specialized selectors if available
        pass

    async def type(self, locator: str, text: str, clear: bool = True) -> None:
        await self.run_cmd(f"fill {locator} \"{text}\"")

    async def is_visible(self, locator: str, timeout: Optional[int] = None) -> bool:
        res = await self.run_cmd(f"get box {locator} --json")
        data = json.loads(res)
        return data.get("success", False)

    async def get_text(self, locator: str) -> str:
        # Not directly supported by current agent-browser CLI in a simple way
        # We might need to extend agent-browser or use eval
        return ""

    async def get_attribute(self, locator: str, attr: str) -> str:
        return ""

    async def execute_script(self, script: str, *args: Any) -> Any:
        b64_script = base64.b64encode(script.encode('utf-8')).decode('utf-8')
        res = await self.run_cmd(f"eval -b {b64_script}")
        return res

    async def switch_to_frame(self, locator: Optional[str] = None) -> None:
        pass

    async def switch_to_window(self, handle: str) -> None:
        pass

    async def get_url(self) -> str:
        # Can be fetched via eval
        res = await self.execute_script("window.location.href")
        return res.strip()

    async def refresh(self) -> None:
        await self.execute_script("window.location.reload()")

    async def back(self) -> None:
        await self.execute_script("window.history.back()")

    async def get_viewport_size(self) -> Dict[str, int]:
        res = await self.execute_script("JSON.stringify({width: window.innerWidth, height: window.innerHeight})")
        return json.loads(res)

    async def wait_until(self, predicate: Callable[[], Any], timeout: int = None) -> bool:
        start_time = asyncio.get_event_loop().time()
        timeout_s = (timeout or 10000) / 1000
        while asyncio.get_event_loop().time() - start_time < timeout_s:
            if await asyncio.to_thread(predicate):
                return True
            await asyncio.sleep(0.5)
        return False

    async def wait_for_condition(self, condition: Any, timeout: int = None) -> Any:
        pass

    async def get_screenshot(self) -> bytes:
        container_path = f"/tmp/screenshot_{self.task_id}.png"
        await self.run_cmd(f"screenshot \"{container_path}\"")
        # Need a way to get file from container. DockerManager has it.
        # But this method is expected to return bytes.
        # I'll implement a temporary local save and read.
        import os
        from pathlib import Path
        local_path = Path(f"/tmp/local_screenshot_{self.task_id}.png")
        DockerManager.get_file_from_container(self.task_id, container_path, local_path)
        data = local_path.read_bytes()
        os.remove(local_path)
        return data

    async def navigate(self, url: str) -> None:
        await self.run_cmd(f"open \"{url}\" --ignore-https-errors")
        # Give it a moment to load and verify
        await asyncio.sleep(2)
        current = await self.get_url()
        logger.info(f"Navigated to: {current}")

    def quit(self) -> None:
        DockerManager.stop_container(self.task_id)
