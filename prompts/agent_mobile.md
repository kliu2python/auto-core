# Mobile Agent LLM Instructions

This document provides context and rules for LLM agents using the `agent-mobile` CLI tool.

## Tool Capabilities
The `agent-mobile` CLI allows you to interact with real mobile devices (iOS/Android) using a set of remote commands. You do not have direct access to the device; you must go through the CLI.

## Workflow Pattern

### 0. Device Selection (usually done by the driver)
For normal execution, select a device directly. Do not create or switch profiles first.
*   **List devices:** `agent-mobile devices`
*   **Select device:** `agent-mobile use <ID_OR_UDID>`
*   **Reserve device:** `agent-mobile claim`
*   **Do not use:** `agent-mobile profile create ...`, `agent-mobile profile use ...`, or `agent-mobile connection set ...` during normal task execution. `agent-mobile use <ID_OR_UDID>` auto-configures pool, provider, and connection details.

### 1. Observation (The "Eyes")
Always begin by capturing the state of the screen.
*   **Command:** `agent-mobile snapshot`
*   **Output:** A list of UI elements with references (e.g., `@e1`, `@e2`), types, and labels.
*   **Strategy:** Map the user's request (e.g., "Open Settings") to a reference ID in the snapshot.

### 2. Action (The "Hands")
Perform interactions based on the references found in the snapshot.
*   **Tap:** `agent-mobile tap @e5` (Prefer `@e` refs over labels for accuracy).
*   **Type:** `agent-mobile type @e2 "my password"`
*   **Scroll:** `agent-mobile scroll --direction down` (Use if the element is not in the current snapshot).

### 3. Verification
Confirm the action worked as expected.
*   **Command:** `agent-mobile snapshot` or `agent-mobile screenshot`
*   **Check:** Does the new UI state reflect the change you intended?

## Technical Constraints & Error Handling

| Error Message | Meaning | Resolution |
| :--- | :--- | :--- |
| `No such option '--device'` | The command used stale syntax. | Use `agent-mobile use <ID>`. |
| `No such option '--owner'` / `--pool` / `--provider` | The command used stale syntax. | Use `agent-mobile use <ID>`; pool and provider are configured automatically. |
| `Remote API returned non-JSON response` after profile changes | A profile command changed the API endpoint away from the working default. | Do not run profile commands; start from the initialized container context and run `agent-mobile use <ID_OR_UDID>`. |
| `device not found` | The control plane cannot find the device ID. | Run `agent-mobile devices`, then `agent-mobile use <ID>`. |
| `no reusable session` | No active connection exists. | Run `agent-mobile snapshot` to trigger a new session. |
| `HTTP 404` | Wrong API URL or invalid Device ID. | Check `agent-mobile current`. |

## Key Rules for AI
- **Precision:** Use `@e<num>` references from the *most recent* snapshot. References change after the screen updates.
- **Statefulness:** The CLI maintains a `context.json` locally. You don't need to re-configure the API or Device between every turn.
- **Profiles:** Do not run profile create/use commands in task execution. The executor image is initialized already, and `agent-mobile use <ID_OR_UDID>` performs discovery.
- **Wait Times:** Remote tasks take 2-10 seconds. Do not spam commands; wait for the result of the previous task.
- **Screenshots:** Use `agent-mobile screenshot` only when you need to see visual styling (colors, images) that the text snapshot doesn't capture.

## Full Example Walkthrough

**Goal:** Find an available iOS device, select it, and open the Settings app.

1.  **Find Available Devices:**
    ```bash
    agent-mobile devices
    ```
    Result identifies: `[ID: 1] [Platform: ios] [Name: iPhone 13] [Available: True]`

2.  **Select the Device:**
    ```bash
    agent-mobile use 1
    ```
    This automatically configures pool and provider details.

3.  **Reserve the Device:**
    ```bash
    agent-mobile claim
    ```

4.  **Observe the Home Screen:**
    ```bash
    agent-mobile snapshot
    ```
    Result identifies: `[@e12] [Button] [label="Settings"]`

5.  **Open Settings:**
    ```bash
    agent-mobile tap @e12
    ```

6.  **Verify Result:**
    ```bash
    agent-mobile snapshot
    ```
    Result confirms the Settings menu is now active.
