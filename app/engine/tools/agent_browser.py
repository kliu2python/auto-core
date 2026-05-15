import subprocess
import json
import os
import logging
from PIL import Image
from langchain_core.tools import tool
from pydantic import BaseModel, Field

logger = logging.getLogger("BrowserTools")

class BrowserOpenSchema(BaseModel):
    url: str = Field(description="The URL to open, e.g., 'https://10.160.13.190'")
    session_id: str = Field(description="The session ID to use for isolation")
    ignore_https_errors: bool = Field(default=True, description="Whether to ignore SSL certificate errors")

class BrowserActionSchema(BaseModel):
    selector: str = Field(description="The element reference (e.g., '@e1') or CSS selector")
    session_id: str = Field(description="The session ID to use for isolation")

class BrowserTypeSchema(BaseModel):
    selector: str = Field(description="The element reference (e.g., '@e1') or CSS selector")
    text: str = Field(description="The text to type or fill")
    session_id: str = Field(description="The session ID to use for isolation")

def run_cli(cmd: str) -> str:
    """Helper to run agent-browser commands."""
    try:
        logger.info(f"Executing CLI: {cmd}")
        # Use shell=True for Windows environment compatibility
        result = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT).decode('utf-8')
        return result
    except subprocess.CalledProcessError as e:
        err_msg = e.output.decode('utf-8')
        logger.error(f"CLI Error: {err_msg}")
        return f"CLI Error: {err_msg}"

@tool("browser_open", args_schema=BrowserOpenSchema)
def browser_open(url: str, session_id: str, ignore_https_errors: bool = True) -> str:
    """Navigates the browser to a URL using agent-browser with session isolation."""
    flag = "--ignore-https-errors" if ignore_https_errors else ""
    return run_cli(f'agent-browser --session {session_id} open "{url}" {flag}')

@tool("browser_snapshot")
def browser_snapshot(session_id: str) -> str:
    """Returns the accessibility tree snapshot with element references for a specific session."""
    return run_cli(f'agent-browser --session {session_id} snapshot')

@tool("browser_click", args_schema=BrowserActionSchema)
def browser_click(selector: str, session_id: str) -> str:
    """Clicks an element using its reference (e.g., '@e1') or selector in a specific session."""
    return run_cli(f'agent-browser --session {session_id} click {selector}')

@tool("browser_type", args_schema=BrowserTypeSchema)
def browser_type(selector: str, text: str, session_id: str) -> str:
    """Types text into an element using its reference (e.g., '@e1') or selector in a specific session."""
    return run_cli(f'agent-browser --session {session_id} type {selector} "{text}"')

@tool("browser_fill", args_schema=BrowserTypeSchema)
def browser_fill(selector: str, text: str, session_id: str) -> str:
    """Fills an input field (clears first) using its reference or selector in a specific session."""
    return run_cli(f'agent-browser --session {session_id} fill {selector} "{text}"')

@tool("browser_press", args_schema=BrowserActionSchema)
def browser_press(selector: str, session_id: str) -> str:
    """Simulates a key press (e.g., 'Enter') on the focused element in a specific session."""
    return run_cli(f'agent-browser --session {session_id} press {selector}')

@tool("browser_screenshot")
def browser_screenshot(session_id: str, path: str) -> str:
    """Captures a screenshot for a specific session."""
    return run_cli(f'agent-browser --session {session_id} screenshot "{path}"')

# Unified tools list for the agent
BROWSER_TOOLS = [
    browser_open,
    browser_snapshot,
    browser_click,
    browser_type,
    browser_fill,
    browser_press,
    browser_screenshot
]
