import subprocess
import json
import logging
import os
from langchain_core.tools import tool
from pydantic import BaseModel, Field
from app.engine.docker_executor import DockerManager

logger = logging.getLogger("MobileTools")

class MobileActionSchema(BaseModel):
    target: str = Field(description="The element reference (e.g., '@e1'), label, or resource-id")
    task_id: str = Field(description="The task ID for container isolation")

class MobileTypeSchema(BaseModel):
    target: str = Field(description="The element reference (e.g., '@e1'), label, or resource-id")
    text: str = Field(description="The text to type")
    task_id: str = Field(description="The task ID for container isolation")
    clear_first: bool = Field(default=False, description="Whether to clear the field before typing")

class MobileScrollSchema(BaseModel):
    direction: str = Field(default="down", description="Direction to scroll: up, down, left, right")
    task_id: str = Field(description="The task ID for container isolation")

def run_mobile_cli(task_id: str, cmd: str) -> str:
    """Helper to run agent-mobile commands inside the executor container."""
    try:
        full_cmd = f"agent-mobile {cmd}"
        logger.info(f"[Mobile:{task_id}] Executing CLI: {full_cmd}")
        result = DockerManager.run_command(task_id, full_cmd)
        
        # Track execution output in the log center
        for line in result.splitlines():
            if line.strip():
                logger.info(f"[Mobile:{task_id}] CLI Output: {line.strip()}")
                
        return result
    except Exception as e:
        logger.error(f"[Mobile:{task_id}] CLI Error: {str(e)}")
        return f"CLI Error: {str(e)}"

@tool("mobile_snapshot", args_schema=BaseModel)
def mobile_snapshot(task_id: str) -> str:
    """Returns the UI element tree snapshot with element references (@e1, @e2, etc.) for a mobile device."""
    return run_mobile_cli(task_id, "snapshot")

@tool("mobile_tap", args_schema=MobileActionSchema)
def mobile_tap(target: str, task_id: str) -> str:
    """Taps on a mobile UI element using its reference (e.g., '@e1'), label, or ID."""
    return run_mobile_cli(task_id, f"tap {target}")

@tool("mobile_type", args_schema=MobileTypeSchema)
def mobile_type(target: str, text: str, task_id: str, clear_first: bool = False) -> str:
    """Types text into a mobile input field. Optionally clears the field first."""
    flag = "--clear-first" if clear_first else ""
    # Escape double quotes for shell
    safe_text = text.replace('"', '\\"')
    return run_mobile_cli(task_id, f"type {target} \"{safe_text}\" {flag}")

@tool("mobile_scroll", args_schema=MobileScrollSchema)
def mobile_scroll(direction: str, task_id: str) -> str:
    """Scrolls the mobile screen in the specified direction (up, down, left, right)."""
    return run_mobile_cli(task_id, f"scroll --direction {direction}")

@tool("mobile_screenshot", args_schema=BaseModel)
def mobile_screenshot(task_id: str, path: str = "./agent-mobile.png") -> str:
    """Captures a screenshot of the mobile device screen."""
    return run_mobile_cli(task_id, f"screenshot --out {path}")

# Unified mobile tools list
MOBILE_TOOLS = [
    mobile_snapshot,
    mobile_tap,
    mobile_type,
    mobile_scroll,
    mobile_screenshot
]
