import json
import base64
import asyncio
import logging
import re
from pathlib import Path
from typing import List, Dict, Any, Optional, Callable
from datetime import datetime

from app.engine.soar.core.driver.playwright_driver import PlaywrightDriver
from app.engine.soar.core.driver.appium_driver import AppiumDriver
from app.engine.soar.core.driver.mobile_cli_driver import MobileCLIDriver
from app.engine.soar.core.mobile.clients import GADSClient, EmulatorCloudClient
from app.engine.tools.uiux_evaluator import UIUXEvaluator
from app.engine.agent.thinker import Thinker
from app.engine.agent.prosecutor import Prosecutor
from app.engine.agent.planner import Planner
from app.engine.docker_executor import DockerManager
from app.engine.soar.registry import registry
from app.core.database import Task, SessionLocal
from app.core.config import DYNAMIC_STEP_MAX_ACTIONS, REPORTS_DIR, load_prompt
from app.engine.reliability import (
    append_execution_event,
    classify_failure,
    load_execution_context,
    save_execution_checkpoint,
)

logger = logging.getLogger("StreamingSupervisor")


def _step_prompt(step: Any) -> str:
    if isinstance(step, str):
        return step

    desc = step.get("description", "")
    expected = step.get("expected_result")
    if expected:
        return f"{desc}\nExpected result: {expected}"
    return desc

class StreamingSupervisor:
    def __init__(self, task_id: str, on_step: Optional[Callable] = None):
        self.task_id = task_id
        self.on_step = on_step
        # task_id already includes 'task_' prefix from worker/DB
        self.report_dir = REPORTS_DIR / task_id
        self.report_dir.mkdir(parents=True, exist_ok=True)
        self.uiux_evaluator = UIUXEvaluator(task_id, self.report_dir)
        self.thinker = Thinker()
        self.prosecutor = Prosecutor()
        self.planner = Planner()
        self.uiux_tasks = set()
        self.history = []
        self.banned_actions = []
        self.completed_steps = set()
        self.current_step_index = 0
        self.recovery_attempts = 0
        self.max_recovery_attempts = 5
        self.step_recovery_attempts = {}
        self.metadata = {"task_id": task_id, "steps": []}
        self.active_emulator_pod = None
        self.ec_client = EmulatorCloudClient()

    async def _trigger_uiux_analysis(self, driver: Any, action_desc: str, img_bytes: Optional[bytes] = None, language: str = "English"):
        try:
            url = await driver.get_url()
            # Guard: Skip if it's a browser error page (Playwright specific)
            if isinstance(driver, PlaywrightDriver) and ("chrome-error://" in url or "about:blank" in url):
                logger.info(f"[{self.task_id}] UI/UX scan skipped: Browser is on an error/blank page ({url})")
                return

            if img_bytes is None:
                img_bytes = await driver.get_screenshot()
            task = asyncio.create_task(self.uiux_evaluator.analyze(img_bytes, action_desc, url, language))
            self.uiux_tasks.add(task)
            task.add_done_callback(self.uiux_tasks.discard)
        except Exception as e:
            logger.warning(f"[{self.task_id}] UI/UX scan skipped: {e}")

    async def _save_assets(self, driver: Any, video_path: str):
        """CRITICAL: Saves all evidence even if task failed."""
        logger.info(f"[{self.task_id}] Finalizing assets for report...")
        try:
            # 1. Save Timeline
            (self.report_dir / "execution_timeline.json").write_text(json.dumps(driver.timeline, indent=2))
            
            # 2. Save Final Metadata
            (self.report_dir / "metadata.json").write_text(json.dumps(self.metadata, indent=2))
            
            # 3. Stop and save recording
            if isinstance(driver, PlaywrightDriver):
                await driver.run_cmd("record stop")
                await asyncio.sleep(2)
                try:
                    DockerManager.get_file_from_container(self.task_id, video_path, self.report_dir / "execution.webm")
                except Exception as ve:
                    logger.warning(f"Failed to pull video: {ve}")
            elif isinstance(driver, MobileCLIDriver):
                try:
                    await driver.stop_recording()
                except Exception as ve:
                    logger.warning(f"Failed to save mobile recording: {ve}")

            # 4. Final UI/UX
            if self.uiux_tasks:
                await asyncio.gather(*self.uiux_tasks, return_exceptions=True)
                await self.uiux_evaluator.generate_final_report()

            # 5. Cleanup Cloud Emulator
            if self.active_emulator_pod:
                logger.info(f"[{self.task_id}] Deleting cloud emulator pod: {self.active_emulator_pod}")
                await self.ec_client.delete_emulator(self.active_emulator_pod)
                self.active_emulator_pod = None

            # 6. Close clients
            await self.ec_client.close()
        except Exception as e:
            logger.error(f"Asset saving failed: {e}")

    async def _handle_browser_interstitials(self, driver: PlaywrightDriver, original_url: str):
        """Bypasses browser-level warnings (HTTPS cert, etc) and handles protocol fallback."""
        try:
            curr_url = await driver.get_url()
            # 1. Chrome Error / Protocol Fallback
            if "chrome-error://" in curr_url:
                if original_url.startswith("https://"):
                    fallback_url = original_url.replace("https://", "http://")
                    logger.info(f"[{self.task_id}] HTTPS blocked. Falling back to HTTP: {fallback_url}")
                    await driver.navigate(fallback_url)
                    return True
            
            # 2. Security Interstitial (The 'Your connection is not private' page)
            # We check the snapshot for 'Advanced' and 'Proceed' buttons
            snapshot = await driver.run_cmd("snapshot")
            if "Advanced" in snapshot and ("Proceed" in snapshot or "unsafe" in snapshot):
                logger.info(f"[{self.task_id}] Detected security interstitial. Attempting bypass...")
                try:
                    await driver.click("text='Advanced'", extra={"thought": "System auto-bypass: Security Warning"})
                    await asyncio.sleep(1)
                    # The link text is usually 'Proceed to [host] (unsafe)'
                    await driver.click("text*='Proceed'", extra={"thought": "System auto-bypass: Security Warning"})
                    await asyncio.sleep(2)
                    return True
                except Exception as e:
                    logger.warning(f"[{self.task_id}] Failed to click bypass buttons: {e}")
            
            return False
        except Exception as e:
            logger.error(f"[{self.task_id}] Error in interstitial handler: {e}")
            return False

    def _restore_execution_context(self):
        context = load_execution_context(self.task_id)
        self.history = context.get("history") or []
        self.banned_actions = context.get("banned_actions") or []
        self.completed_steps = set(context.get("completed_steps") or [])
        self.current_step_index = context.get("current_step_index") or 0
        self.recovery_attempts = context.get("recovery_attempts") or 0
        self.max_recovery_attempts = context.get("max_recovery_attempts") or 5

    def _checkpoint(self, **kwargs):
        state = save_execution_checkpoint(
            self.task_id,
            completed_steps=sorted(self.completed_steps),
            history=self.history,
            recovery_attempts=self.recovery_attempts,
            **kwargs,
        )
        return state

    async def run_execution(self, url: str, goal: str, plan: Any, platform: str = "web", platform_config: Optional[str] = None, group_id: Optional[int] = None, email_creds: Optional[Dict[str, str]] = None, enable_uiux: bool = True, language: str = "English", resume: bool = False):
        logger.info(f"[{self.task_id}] Orchestrating mission ({platform}): {goal}")
        self.metadata.update({"url": url, "goal": goal, "platform": platform, "group_id": group_id, "start_at": datetime.utcnow().isoformat()})
        if resume:
            self._restore_execution_context()
            append_execution_event(self.task_id, {
                "type": "resume",
                "current_step_index": self.current_step_index,
                "completed_steps": sorted(self.completed_steps),
                "recovery_attempts": self.recovery_attempts,
            })
        
        video_container_path = f"/tmp/video_{self.task_id}.webm"
        driver = None
        execution_start = asyncio.get_event_loop().time()
        final_verified = False

        try:
            if platform == "web":
                DockerManager.start_container(self.task_id)
                driver = PlaywrightDriver(self.task_id, on_step=self.on_step)
                if email_creds: driver.credentials = email_creds

                # Sync recording
                await driver.run_cmd(f"record start \"{video_container_path}\"")
                for _ in range(10):
                    try:
                        size = DockerManager.run_command(self.task_id, f"stat -c %s {video_container_path}")
                        if int(size.strip()) > 0: break
                    except: pass
                    await asyncio.sleep(0.5)
                
                driver.reset_timer()
                await driver.navigate(url)
                await self._handle_browser_interstitials(driver, url)
            else:
                # Mobile Platform Initialization
                DockerManager.start_container(self.task_id)
                config = json.loads(platform_config) if platform_config else {}
                
                if platform == "android_emulator":
                    version = config.get("version", "14")
                    # Push status update to UI
                    if self.on_step:
                        await self.on_step({
                            "task_id": self.task_id,
                            "status": "running",
                            "action": f"Provisioning Cloud Emulator (v{version})...",
                            "plan_step_desc": "Allocating cloud resources for Android emulator"
                        })
                    
                    res = await self.ec_client.provision_and_wait(version)
                    if not res:
                        raise RuntimeError(f"Failed to provision cloud emulator (version {version})")
                    
                    self.active_emulator_pod = res["pod_name"]
                    adb_port = res["adb_port"]
                    
                    # Merge dynamic provisioning info into existing config (retains local_app_path, etc)
                    config.update({
                        "server_url": f"http://10.160.24.88:{adb_port}/wd/hub",
                        "platform": "android",
                        "udid": f"10.160.24.88:{adb_port}",
                        "provider": "emulator_cloud",
                        "owner": "automation",
                        "pool": "cloud"
                    })
                    driver = MobileCLIDriver(self.task_id, on_step=self.on_step)
                    await driver.connect(config)
                elif platform in ["android_real", "ios_real", "mobile"]:
                    # Real devices or generic mobile also use MobileCLIDriver
                    driver = MobileCLIDriver(self.task_id, on_step=self.on_step)
                    await driver.connect(config)
                else:
                    # Fallback to direct Appium for legacy or untracked configs
                    executor_url = config.get("server_url", "http://localhost:4723/wd/hub")
                    caps = config.get("capabilities", {})
                    driver = AppiumDriver(self.task_id, caps, executor_url, on_step=self.on_step)
                    await driver.connect()

                if isinstance(driver, MobileCLIDriver):
                    await driver.start_recording()

                driver.platform_config = config
                if url: await driver.navigate(url)

            # PHASE 1: Plan Execution
            plan_steps = []
            if isinstance(plan, list): plan_steps = plan
            elif isinstance(plan, dict) and "steps" in plan: plan_steps = plan["steps"]
            
            for i, step in enumerate(plan_steps):
                if i in self.completed_steps:
                    continue
                self.current_step_index = i
                self._checkpoint(current_step_index=i, current_action_index=0)
                append_execution_event(self.task_id, {"type": "step_started", "step_index": i})
                step_start_rel = asyncio.get_event_loop().time() - execution_start
                is_lego = False
                action_name = None
                params = {}
                
                if isinstance(step, dict):
                    if step.get("step_type") == "lego" or step.get("is_lego"):
                        is_lego = True
                        action_name = step.get("action_name") or step.get("action")
                        params = step.get("params") or {}
                    elif "action" in step:
                        is_lego = True
                        action_name = step["action"]
                        params = step.get("params", {})

                if is_lego and action_name:
                    logger.info(f"[{self.task_id}] Lego Step {i+1}: {action_name}")
                    # Push high-level status to UI
                    if self.on_step:
                         await self.on_step({
                             "task_id": self.task_id,
                             "status": "running",
                             "action": f"Lego: {action_name}",
                             "plan_step_desc": f"Lego Block: {action_name}",
                             "screenshot": base64.b64encode(await driver.get_screenshot()).decode('utf-8')
                         })
                    
                    if action_name in ["core.web.custom_action", "core.custom_action"]:
                        await self._run_dynamic_step(params.get("goal", goal), i, driver, email_creds, enable_uiux, language, execution_start)
                    else:
                        await self._run_with_recovery(
                            lambda: registry.execute(action_name, driver, **params),
                            params.get("goal") or action_name,
                            i,
                            driver,
                            email_creds,
                            language,
                        )
                        if enable_uiux: await self._trigger_uiux_analysis(driver, f"Lego: {action_name}", language=language)
                    
                    self.metadata["steps"].append({"type": "lego", "action": action_name, "start_ts": step_start_rel})
                else:
                    step_desc = _step_prompt(step)
                    await self._run_dynamic_step(step_desc, i, driver, email_creds, enable_uiux, language, execution_start)
                    self.metadata["steps"].append({"type": "dynamic", "description": step_desc, "start_ts": step_start_rel})
                self.completed_steps.add(i)
                self._checkpoint(current_step_index=i + 1, current_action_index=0)
                append_execution_event(self.task_id, {"type": "step_completed", "step_index": i})

            # PHASE 2: AI Exploration
            if not getattr(driver, "_session_terminated", False):
                for attempt in range(5):
                    verify = await self.prosecutor.call(img_bin=await driver.get_screenshot(), step_desc=goal)
                    if verify.step_completed:
                        final_verified = True
                        break
                    await self._run_dynamic_step(goal, 99 + attempt, driver, email_creds, enable_uiux, language, execution_start)

            await self._save_assets(driver, video_container_path)
            return final_verified

        except Exception as e:
            logger.error(f"Execution Error: {e}")
            category = classify_failure(e)
            self._checkpoint(last_error=str(e), failure_category=category)
            append_execution_event(self.task_id, {
                "type": "terminal_failure",
                "current_step_index": self.current_step_index,
                "failure_category": category,
                "error": str(e),
                "recovery_attempts": self.recovery_attempts,
            })
            if driver: await self._save_assets(driver, video_container_path)
            raise e
        finally:
            if driver:
                driver.quit()
            else:
                DockerManager.stop_container(self.task_id)

    async def _run_with_recovery(self, operation, step_goal: str, step_idx: int, driver: Any, email_creds, language):
        while True:
            try:
                return await operation()
            except Exception as e:
                category = classify_failure(e)
                recovered = await self._attempt_recovery(category, str(e), step_goal, step_idx, driver, email_creds, language)
                if not recovered:
                    self._checkpoint(last_error=str(e), failure_category=category)
                    raise

    async def _attempt_recovery(self, category: str, error: str, step_goal: str, step_idx: int, driver: Any, email_creds, language) -> bool:
        if category not in {"ai_inference_error", "screenshot_error", "element_not_found", "no_ui_progress", "loading_timeout", "browser_or_container_error"}:
            return False
        step_attempts = self.step_recovery_attempts.get(step_idx, 0)
        if step_attempts >= 2 or self.recovery_attempts >= self.max_recovery_attempts:
            return False

        self.step_recovery_attempts[step_idx] = step_attempts + 1
        self.recovery_attempts += 1
        self._checkpoint(last_error=error, failure_category=category, recovery_started_at=datetime.utcnow())
        append_execution_event(self.task_id, {
            "type": "recovery_started",
            "step_index": step_idx,
            "failure_category": category,
            "error": error,
            "attempt": self.recovery_attempts,
        })

        try:
            if category == "loading_timeout":
                await asyncio.sleep(3)
                await driver.get_screenshot()
            elif category == "no_ui_progress":
                if hasattr(driver, "refresh"):
                    await driver.refresh()
                    await asyncio.sleep(2)
            elif category == "element_not_found":
                if hasattr(driver, "scroll_to"):
                    await driver.scroll_to("down", extra={"thought": "Recovery: search alternate visible area"})
                    await asyncio.sleep(1)
            elif category == "browser_or_container_error":
                DockerManager.stop_container(self.task_id)
                DockerManager.start_container(self.task_id)
                return False
            elif category == "screenshot_error":
                await asyncio.sleep(1)
                await driver.get_screenshot()
            elif category == "ai_inference_error":
                await asyncio.sleep(2)

            try:
                if isinstance(driver, PlaywrightDriver):
                    await self._handle_browser_interstitials(driver, await driver.get_url())
            except Exception:
                pass

            if step_attempts == 1:
                img = await driver.get_screenshot()
                snapshot = await driver.run_cmd("snapshot") if isinstance(driver, PlaywrightDriver) else await driver.get_snapshot()
                decision = await self.thinker.call(
                    img_bin=img,
                    step_desc=step_goal,
                    feedback=f"Recovery needed after {category}: {error}. Choose one safe corrective action. Avoid banned actions.",
                    history=self.history,
                    banned=self.banned_actions,
                    knowledge=load_prompt("agent_mobile.md") if isinstance(driver, MobileCLIDriver) else "",
                    snapshot=snapshot,
                    credentials=email_creds,
                )
                await self._execute_decision(driver, decision, step_goal)

            self._checkpoint(recovery_finished_at=datetime.utcnow())
            append_execution_event(self.task_id, {
                "type": "recovery_finished",
                "step_index": step_idx,
                "failure_category": category,
                "attempt": self.recovery_attempts,
            })
            return True
        except Exception as recovery_error:
            self._checkpoint(
                last_error=f"Recovery failed after {category}: {recovery_error}",
                failure_category=classify_failure(recovery_error),
                recovery_finished_at=datetime.utcnow(),
            )
            append_execution_event(self.task_id, {
                "type": "recovery_failed",
                "step_index": step_idx,
                "failure_category": category,
                "error": str(recovery_error),
                "attempt": self.recovery_attempts,
            })
            return False

    async def _execute_decision(self, driver: Any, decision: Any, step_goal: str):
        target = decision.element_ref or decision.element_name
        extra = {"thought": decision.thought, "plan_step_desc": step_goal}
        if decision.action == "click":
            await driver.click(target, extra=extra)
        elif decision.action in ["input", "type"]:
            decision.text = self._resolve_input_text(decision, step_goal)
            await driver.type(target, decision.text, extra=extra)
        elif decision.action == "start_app":
            app_target = decision.text or decision.element_name or target
            if hasattr(driver, "start_app"):
                await driver.start_app(app_target, extra=extra)
            elif hasattr(driver, "activate_app"):
                await driver.activate_app(app_target)
            else:
                await driver.click(app_target, extra=extra)
        elif decision.action == "scroll":
            if hasattr(driver, "scroll_into_view") and decision.element_ref:
                await driver.scroll_into_view(decision.element_ref, extra=extra)
            elif hasattr(driver, "scroll_to"):
                await driver.scroll_to(decision.text or "down", extra=extra)
        elif decision.action == "refresh":
            await driver.refresh()
            await asyncio.sleep(2)
        elif decision.action == "wait":
            await asyncio.sleep(3)
        elif decision.action == "error":
            raise RuntimeError(f"AI recovery reported terminal error: {decision.thought}")

    def _resolve_input_text(self, decision: Any, step_goal: str) -> Optional[str]:
        """Prefer explicit quoted values from the planned step over model-invented placeholders."""
        text = decision.text
        target_context = " ".join(
            str(x or "")
            for x in [
                getattr(decision, "element_name", None),
                getattr(decision, "element_ref", None),
                getattr(decision, "thought", None),
            ]
        ).lower()

        normalized_target = re.sub(r"[^a-z0-9]+", " ", target_context).strip()

        field_patterns = [
            (("first", "name"), [
                r"['\"]([^'\"]+)['\"]\s+in\s+the\s+['\"]?first\s+name['\"]?\s+field",
                r"first\s+name\s*:\s*([^\r\n,;]+)",
            ]),
            (("last", "name"), [
                r"['\"]([^'\"]+)['\"]\s+in\s+the\s+['\"]?last\s+name['\"]?\s+field",
                r"last\s+name\s*:\s*([^\r\n,;]+)",
            ]),
            (("email",), [
                r"['\"]([^'\"]+)['\"]\s+in\s+the\s+['\"]?email(?:\s+address)?['\"]?\s+field",
                r"email\s*:\s*([^\r\n,;]+)",
            ]),
            (("password",), [
                r"['\"]([^'\"]+)['\"]\s+in\s+the\s+['\"]?password['\"]?\s+field",
                r"password\s*:\s*([^\r\n,;]+)",
            ]),
            (("birth",), [
                r"['\"]([^'\"]+)['\"]\s+in\s+the\s+['\"]?(?:dob|date\s+of\s+birth|birthday)['\"]?\s+field",
                r"(?:dob|date\s+of\s+birth|birthday)\s*:\s*([^\r\n,;]+)",
            ]),
            (("account", "name"), [
                r"account\s+name\s+['\"]([^'\"]+)['\"]",
                r"account\s+name\s*:\s*([^\r\n,;]+)",
            ]),
            (("secret",), [
                r"secret\s+(?:code|key)\s+['\"]([^'\"]+)['\"]",
                r"secret\s+(?:code|key)\s*:\s*([^\r\n,;]+)",
            ]),
        ]

        for keywords, patterns in field_patterns:
            if all(keyword in normalized_target for keyword in keywords):
                for pattern in patterns:
                    match = re.search(pattern, step_goal, flags=re.IGNORECASE)
                    if not match:
                        continue
                    planned_text = match.group(1).strip().strip(".")
                    if text != planned_text:
                        logger.info(
                            "[%s] Overriding AI input text for %s field: planned literal will be used.",
                            self.task_id,
                            "/".join(keywords),
                        )
                    return planned_text

        return text

    def _error_decision_claims_step_complete(self, decision: Any) -> bool:
        thought = (getattr(decision, "thought", "") or "").lower()
        completion_markers = (
            "already installed",
            "already completed",
            "step is complete",
            "step complete",
            "is complete",
            "goal is met",
            "strategic step is already done",
            "strategic step is complete",
            "use 'finish'",
            'action "finish"',
            "action 'finish'",
        )
        return any(marker in thought for marker in completion_markers)

    async def _run_dynamic_step(self, step_goal: str, step_idx: int, driver: Any, email_creds, enable_uiux, language, execution_start):
        max_actions = DYNAMIC_STEP_MAX_ACTIONS
        last_feedback = ""
        consecutive_stuck = 0
        a = 0
        while max_actions <= 0 or a < max_actions:
            self._checkpoint(current_step_index=step_idx, current_action_index=a)
            # 1. State BEFORE action
            img_before = await driver.get_screenshot()
            
            if isinstance(driver, PlaywrightDriver):
                snapshot = await driver.run_cmd("snapshot")
            else:
                snapshot = await driver.get_snapshot()
            
            try:
                verify_before = await self.prosecutor.call(img_bin=img_before, step_desc=step_goal)
                if verify_before.step_completed:
                    self.completed_steps.add(step_idx)
                    self.history.append({
                        "action": "finish",
                        "element": None,
                        "thought": f"Pre-check completed: {verify_before.reason}",
                        "success": True,
                    })
                    self._checkpoint(current_step_index=step_idx + 1, current_action_index=0)
                    return
            except Exception as e:
                logger.warning(f"[{self.task_id}] Pre-action verification skipped: {e}")

            knowledge = load_prompt("agent_mobile.md") if isinstance(driver, MobileCLIDriver) else ""

            decision = await self.thinker.call(
                img_bin=img_before,
                step_desc=step_goal,
                feedback=last_feedback,
                history=self.history,
                banned=self.banned_actions,
                knowledge=knowledge,
                snapshot=snapshot,
                credentials=email_creds
            )
            
            if decision.action == "wait":
                await asyncio.sleep(3)
                last_feedback = ""
                a += 1
                continue
            
            if decision.action == "finish":
                return

            if decision.action == "error":
                if self._error_decision_claims_step_complete(decision):
                    logger.info(f"[{self.task_id}] Treating contradictory AI error as step completion: {decision.thought[:300]}")
                    self.completed_steps.add(step_idx)
                    self.history.append({
                        "action": "finish",
                        "element": None,
                        "thought": decision.thought,
                        "success": True,
                    })
                    self._checkpoint(current_step_index=step_idx + 1, current_action_index=0)
                    return
                raise RuntimeError(f"AI reported terminal error: {decision.thought}")

            target = decision.element_ref or decision.element_name
            action_error = None
            extra = {"thought": decision.thought, "plan_step_desc": step_goal}
            
            try:
                if decision.action == "fetch_otp":
                    if hasattr(driver, "fetch_otp"):
                        otp = await driver.fetch_otp()
                        if otp: await driver.type(target, otp, extra=extra)
                    else:
                        logger.warning("Driver does not support fetch_otp")
                else:
                    await self._execute_decision(driver, decision, step_goal)
            except Exception as e:
                action_error = str(e)
                logger.warning(f"[{self.task_id}] Action failed: {action_error}")
                category = classify_failure(e)
                if await self._attempt_recovery(category, action_error, step_goal, step_idx, driver, email_creds, language):
                    action_error = None

            # 2. State AFTER action
            img_after = await driver.get_screenshot()
            if isinstance(driver, PlaywrightDriver):
                snapshot_after = await driver.run_cmd("snapshot")
            else:
                snapshot_after = await driver.get_snapshot()
            
            # --- STATE INTEGRITY CHECK ---
            ui_changed = (snapshot != snapshot_after)
            
            # --- PERSISTENCE FIX: Save step data to timeline and disk ---
            if driver.timeline:
                driver.timeline[-1]["thought"] = decision.thought
                if action_error:
                    driver.timeline[-1]["error"] = action_error
                try:
                    (self.report_dir / "execution_timeline.json").write_text(json.dumps(driver.timeline, indent=2))
                except: pass

            try:
                img_path = self.report_dir / f"step_{step_idx}_{a}.png"
                img_path.write_bytes(img_after)
                self._checkpoint(current_step_index=step_idx, current_action_index=a + 1, last_snapshot_path=img_path)
            except: pass

            history_item = {
                "action": decision.action, 
                "element": target, 
                "thought": decision.thought,
                "success": action_error is None and (ui_changed or decision.action in ["wait", "refresh"])
            }
            
            if action_error:
                history_item["error"] = action_error
                consecutive_stuck += 1
                last_feedback = f"Last action '{decision.action}' on '{target}' failed: {action_error}. Re-think your approach."
                # Add to banned actions to avoid repeating the same mistake
                banned_entry = f"Action: {decision.action}, Target: {target}"
                if banned_entry not in self.banned_actions:
                    self.banned_actions.append(banned_entry)
            elif not ui_changed and decision.action not in ["wait", "refresh"]:
                consecutive_stuck += 1
                last_feedback = f"Action '{decision.action}' on '{target}' executed but the UI DID NOT CHANGE. " \
                                "This usually means the element is non-interactive or blocked. Try a different element or approach."
                # Also ban this if it happens twice
                if len(self.history) > 0 and self.history[-1]["element"] == target and not self.history[-1]["success"]:
                    banned_entry = f"Action: {decision.action}, Target: {target}"
                    if banned_entry not in self.banned_actions:
                        self.banned_actions.append(banned_entry)
            else:
                last_feedback = ""
                # 3. VERIFY after action (only if action didn't error)
                verify = await self.prosecutor.call(img_bin=img_after, step_desc=step_goal)
                if verify.step_completed: 
                    self.history.append(history_item)
                    self.completed_steps.add(step_idx)
                    self._checkpoint(current_step_index=step_idx + 1, current_action_index=0)
                    return
                
                # Check if we are repeating the exact same action-target pair
                if len(self.history) > 0:
                    prev = self.history[-1]
                    if prev["action"] == decision.action and prev["element"] == target:
                        consecutive_stuck += 1
                        last_feedback = f"Action '{decision.action}' on '{target}' was repeated but goal still not reached. TRY SOMETHING ELSE."
                        # Explicitly ban after a repeated attempt with no progress
                        banned_entry = f"Action: {decision.action}, Target: {target}"
                        if banned_entry not in self.banned_actions:
                            self.banned_actions.append(banned_entry)
                    else:
                        consecutive_stuck = 0 # Progress of some sort (at least different action)
                else:
                    consecutive_stuck = 0

            self.history.append(history_item)
            self._checkpoint(current_step_index=step_idx, current_action_index=a + 1)

            
            if enable_uiux:
                await self._trigger_uiux_analysis(driver, f"AI: {decision.action}", img_bytes=img_after, language=language)
            
            if consecutive_stuck >= 3:
                last_feedback = f"TACTICAL WARNING: You have failed to progress for {consecutive_stuck} consecutive actions. " \
                                "MUST RE-THINK strategy. Try: 1) Alternative elements, 2) Checking for iframes/modals, " \
                                "3) Scrolling, 4) Refreshing or 5) Use 'error' if blocked."
            
            if consecutive_stuck >= 5:
                error = RuntimeError(f"Aborting: Stuck for {consecutive_stuck} actions without progress on goal: {step_goal}")
                category = classify_failure(error)
                if await self._attempt_recovery(category, str(error), step_goal, step_idx, driver, email_creds, language):
                    consecutive_stuck = 0
                    last_feedback = "Recovery ran after repeated no-progress actions. Continue with a different approach."
                    a += 1
                    continue
                raise error

            if max_actions > 0 and a == max_actions - 1:
                error = RuntimeError(f"Goal not met after {max_actions} actions: {step_goal}")
                self._checkpoint(last_error=str(error), failure_category=classify_failure(error))
                raise error
            a += 1
