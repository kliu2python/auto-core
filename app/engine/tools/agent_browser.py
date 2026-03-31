import subprocess
import json
import os
import logging
from PIL import Image
from langchain_core.tools import tool
from pydantic import BaseModel, Field
from app.core.config import LIB_DIR

# Ensure the library path matches our project's material_library
LIBRARY_PATH = LIB_DIR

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

class CaptureSchema(BaseModel):
    ref: str = Field(description="The reference ID of the element from snapshot, e.g., '@e1'")
    element_name: str = Field(description="Descriptive name for the saved material, e.g., 'login_button'")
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

@tool("capture_ui_material", args_schema=CaptureSchema)
def capture_ui_material(ref: str, element_name: str, session_id: str) -> str:
    """
    Locates a web element via @ref, captures its exact location, 
    crops it from a screenshot, and saves it to the Material Library for a specific session.
    """
    try:
        # 1. Get exact Bounding Box
        box_output = run_cli(f'agent-browser --session {session_id} get box {ref} --json')
        box_data = json.loads(box_output)
        if not box_data.get("success"):
            return f"Error: Could not retrieve coordinates for {ref}."
        
        coords = box_data["data"]
        
        # 2. Capture Screenshot
        temp_path = os.path.join(LIBRARY_PATH, f"last_capture_{session_id}.png")
        run_cli(f'agent-browser --session {session_id} screenshot "{temp_path}"')

        # 3. Crop and Save
        with Image.open(temp_path) as img:
            left, top = int(coords['x']), int(coords['y'])
            right, bottom = left + int(coords['width']), top + int(coords['height'])
            crop = img.crop((left, top, right, bottom))
            
            final_path = LIBRARY_PATH / f"{element_name}.png"
            crop.save(final_path)
            
            # Save metadata so sync_library knows about it
            meta_path = final_path.with_suffix(".json")
            meta_path.write_text(json.dumps({
                "name": element_name,
                "ref": ref,
                "coords": coords,
                "original_rel_path": f"captured/{element_name}.png"
            }))

        return f"Material '{element_name}' captured and saved successfully at {final_path}."
    except Exception as e:
        return f"Capture failed: {str(e)}"

# Unified tools list for the agent
BROWSER_TOOLS = [
    browser_open,
    browser_snapshot,
    browser_click,
    browser_type,
    browser_fill,
    browser_press,
    capture_ui_material,
    browser_screenshot
]
