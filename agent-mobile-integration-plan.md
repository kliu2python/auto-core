# agent-mobile Integration Plan

This document outlines the steps to integrate the `agent-mobile` CLI tool into the existing server and worker system for mobile automation.

## Phase 1: Environment Setup
- [ ] **Modify `Dockerfile.executor`**:
    - Copy the `agent-mobile/` directory into the container.
    - Install `agent-mobile` in editable mode: `pip install -e /app/agent-mobile`.
    - Ensure dependencies (Typer, requests, rich) are installed.
- [ ] **Modify `Dockerfile` (Main Server)**:
    - Install `agent-mobile` dependencies to support tool schema definitions.
- [ ] **Update `requirements.txt`**:
    - Add `typer`, `requests`, `rich` (if not present) to ensure environment consistency.

## Phase 2: Tool Implementation (`app/engine/tools/agent_mobile.py`)
- [ ] **Create `agent_mobile.py`**:
    - Implement `run_mobile_cli(cmd)` helper to execute commands in the task container.
    - Define LangChain tools:
        - `mobile_snapshot`: Get UI element tree.
        - `mobile_tap`: Tap an element (by ref or label).
        - `mobile_type`: Type text into an element.
        - `mobile_scroll`: Scroll or swipe.
        - `mobile_screenshot`: Capture and download device screen.
- [ ] **Export tools**:
    - Add `MOBILE_TOOLS` to `app/engine/tools/__init__.py`.

## Phase 3: Driver Development (`app/engine/soar/core/driver/mobile_cli_driver.py`)
- [ ] **Implement `MobileCLIDriver`**:
    - Inherit from `BaseDriver`.
    - Map `BaseDriver` methods to `agent-mobile` CLI commands:
        - `click` -> `agent-mobile tap`
        - `type` -> `agent-mobile type`
        - `navigate` -> `agent-mobile snapshot` (to ensure session)
        - `get_snapshot` -> `agent-mobile snapshot --json`
        - `get_screenshot` -> `agent-mobile screenshot`
    - Implement `connect()` to handle `agent-mobile connection set` using provided `platform_config`.

## Phase 4: Supervisor & AI Integration
- [ ] **Update `StreamingSupervisor`**:
    - In `run_execution`, instantiate `MobileCLIDriver` when `platform` is "mobile" or starts with "android"/"ios".
    - Pass `platform_config` (containing UDID, server URL, etc.) to the driver.
- [ ] **Update `Thinker` / `Prosecutor`**:
    - Ensure they can handle the output format of `agent-mobile` snapshots.

## Phase 5: Testing & Validation
- [ ] **Smoke Test**: Verify `agent-mobile --help` works in the executor container.
- [ ] **Integration Test**: Run a basic mobile mission using the CLI-driven approach.
