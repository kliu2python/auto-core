import json
import base64
import asyncio
import logging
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
from app.core.config import REPORTS_DIR, load_prompt

logger = logging.getLogger("StreamingSupervisor")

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

    async def run_execution(self, url: str, goal: str, plan: Any, platform: str = "web", platform_config: Optional[str] = None, group_id: Optional[int] = None, email_creds: Optional[Dict[str, str]] = None, enable_uiux: bool = True, language: str = "English"):
        logger.info(f"[{self.task_id}] Orchestrating mission ({platform}): {goal}")
        self.metadata.update({"url": url, "goal": goal, "platform": platform, "group_id": group_id, "start_at": datetime.utcnow().isoformat()})
        
        video_container_path = f"/tmp/video_{self.task_id}.webm"
        driver = None
        execution_start = asyncio.get_event_loop().time()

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

                if url: await driver.navigate(url)

            # PHASE 1: Plan Execution
            plan_steps = []
            if isinstance(plan, list): plan_steps = plan
            elif isinstance(plan, dict) and "steps" in plan: plan_steps = plan["steps"]
            
            for i, step in enumerate(plan_steps):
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
                        await registry.execute(action_name, driver, **params)
                        if enable_uiux: await self._trigger_uiux_analysis(driver, f"Lego: {action_name}", language=language)
                    
                    self.metadata["steps"].append({"type": "lego", "action": action_name, "start_ts": step_start_rel})
                else:
                    step_desc = step if isinstance(step, str) else step.get("description", "")
                    await self._run_dynamic_step(step_desc, i, driver, email_creds, enable_uiux, language, execution_start)
                    self.metadata["steps"].append({"type": "dynamic", "description": step_desc, "start_ts": step_start_rel})

            # PHASE 2: AI Exploration
            for attempt in range(5):
                verify = await self.prosecutor.call(img_bin=await driver.get_screenshot(), step_desc=goal)
                if verify.step_completed: break
                await self._run_dynamic_step(goal, 99 + attempt, driver, email_creds, enable_uiux, language, execution_start)

            await self._save_assets(driver, video_container_path)

        except Exception as e:
            logger.error(f"Execution Error: {e}")
            if driver: await self._save_assets(driver, video_container_path)
            raise e
        finally:
            if driver:
                driver.quit()
            else:
                DockerManager.stop_container(self.task_id)

    async def _run_dynamic_step(self, step_goal: str, step_idx: int, driver: Any, email_creds, enable_uiux, language, execution_start):
        max_actions = 10
        last_feedback = ""
        consecutive_stuck = 0
        for a in range(max_actions):
            # 1. State BEFORE action
            img_before = await driver.get_screenshot()
            
            if isinstance(driver, PlaywrightDriver):
                snapshot = await driver.run_cmd("snapshot")
            else:
                snapshot = await driver.get_snapshot()
            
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
                continue
            
            if decision.action == "finish":
                return

            if decision.action == "error":
                raise RuntimeError(f"AI reported terminal error: {decision.thought}")

            target = decision.element_ref or decision.element_name
            action_error = None
            extra = {"thought": decision.thought, "plan_step_desc": step_goal}
            
            try:
                if decision.action == "click":
                    await driver.click(target, extra=extra)
                elif decision.action in ["input", "type"]:
                    await driver.type(target, decision.text, extra=extra)
                elif decision.action == "fetch_otp":
                    if hasattr(driver, "fetch_otp"):
                        otp = await driver.fetch_otp()
                        if otp: await driver.type(target, otp, extra=extra)
                    else:
                        logger.warning("Driver does not support fetch_otp")
                elif decision.action == "scroll":
                    if hasattr(driver, "scroll_into_view") and decision.element_ref:
                        await driver.scroll_into_view(decision.element_ref, extra=extra)
                    elif hasattr(driver, "scroll_to"):
                        await driver.scroll_to(decision.text or "down", extra=extra)
                elif decision.action == "refresh":
                    await driver.refresh()
                    await asyncio.sleep(2)
            except Exception as e:
                action_error = str(e)
                logger.warning(f"[{self.task_id}] Action failed: {action_error}")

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

            
            if enable_uiux:
                await self._trigger_uiux_analysis(driver, f"AI: {decision.action}", img_bytes=img_after, language=language)
            
            if consecutive_stuck >= 3:
                last_feedback = f"TACTICAL WARNING: You have failed to progress for {consecutive_stuck} consecutive actions. " \
                                "MUST RE-THINK strategy. Try: 1) Alternative elements, 2) Checking for iframes/modals, " \
                                "3) Scrolling, 4) Refreshing or 5) Use 'error' if blocked."
            
            if consecutive_stuck >= 5:
                raise RuntimeError(f"Aborting: Stuck for {consecutive_stuck} actions without progress on goal: {step_goal}")

            if a == max_actions - 1: raise RuntimeError(f"Goal not met after {max_actions} actions: {step_goal}")
