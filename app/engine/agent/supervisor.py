import asyncio
import json
import base64
import os
import uuid
import logging
from typing import Optional, List, Callable, Dict, Any
from app.models.schemas import StrategicPlan, ActionDecision
from app.core.config import REPORTS_DIR
from .planner import Planner
from .thinker import Thinker
from .prosecutor import Prosecutor
from app.engine.docker_executor import DockerManager
from app.engine.tools.otp_fetcher import fetch_otp_from_email
from app.engine.tools.uiux_evaluator import UIUXEvaluator
from app.core.database import SessionLocal, MetaTestCase
from app.engine.soar.registry import registry
from app.engine.soar.core.driver.playwright_driver import PlaywrightDriver

logger = logging.getLogger("Supervisor")
logger.setLevel(logging.INFO)

class StreamingSupervisor:
    def __init__(self, task_id: Optional[str] = None, on_step: Callable = None):
        self.task_id = task_id or f"task_{uuid.uuid4().hex[:8]}"
        self.on_step = on_step
        self.history = []
        self.is_stopped = False
        self.uiux_tasks = set()
        
        self.report_dir = REPORTS_DIR / self.task_id
        self.report_dir.mkdir(parents=True, exist_ok=True)
        
        self.uiux_evaluator = UIUXEvaluator(self.task_id)
        logger.info(f"[{self.task_id}] Supervisor (Host Orchestrator) ready with UIUXEvaluator.")

    async def _trigger_uiux_analysis(self, driver: PlaywrightDriver, action_desc: str, language: str = "English"):
        """Helper to capture screenshot and trigger UI/UX analysis in background."""
        try:
            url = await driver.get_url()
            img_bytes = await driver.get_screenshot()
            task = asyncio.create_task(self.uiux_evaluator.analyze(img_bytes, action_desc, url, language))
            self.uiux_tasks.add(task)
            task.add_done_callback(self.uiux_tasks.discard)
        except Exception as e:
            logger.warning(f"[{self.task_id}] Failed to trigger UI/UX analysis: {e}")

    async def run_execution(self, url: str, goal: str, plan: Any, group_id: Optional[int] = None, email_creds: Optional[Dict[str, str]] = None, enable_uiux: bool = True, language: str = "English"):
        """
        Orchestration Loop:
        FastAPI Host (Brain) <-> Docker Container (Body)
        Supports both legacy strategic steps and new Lego-block sequences.
        """
        logger.info(f"[{self.task_id}] Orchestrating mission in Docker: {url} (UIUX: {enable_uiux})")
        
        elements_dir = self.report_dir / "elements"
        elements_dir.mkdir(parents=True, exist_ok=True)

        metadata = {"task_id": self.task_id, "url": url, "goal": goal, "group_id": group_id, "steps": []}
        feedback = ""

        try:
            DockerManager.start_container(self.task_id)
            driver = PlaywrightDriver(self.task_id)
            
            # Start recording (Fix: added 'start')
            video_container_path = f"/tmp/video_{self.task_id}.webm"
            await driver.run_cmd(f"record start \"{video_container_path}\"")
            
            await driver.navigate(url)
            # Initial UIUX scan for the landing page
            if enable_uiux:
                await self._trigger_uiux_analysis(driver, "Navigate to URL", language=language)

            # Determine if plan is legacy (list of strings/objects with desc) or new Lego (list of blocks)
            # Lego format: [{"action": "...", "params": {...}, "thought": "..."}]
            if not plan:
                logger.warning(f"[{self.task_id}] No plan provided for execution.")
                steps = []
            else:
                steps = plan if isinstance(plan, list) else plan.get("steps", [])
            
            execution_start = asyncio.get_event_loop().time()
            for i, step in enumerate(steps):
                if self.is_stopped: break
                
                step_start_rel = asyncio.get_event_loop().time() - execution_start
                
                # CASE: Registered Lego Block (Prioritize this for efficiency)
                if isinstance(step, dict) and step.get("is_lego") and step.get("lego_id"):
                    lego_id = step["lego_id"]
                    logger.info(f"[{self.task_id}] Executing Registered Lego Block: ID={lego_id}")
                    
                    db = SessionLocal()
                    try:
                        lego_block = db.query(MetaTestCase).filter(MetaTestCase.id == lego_id).first()
                        if lego_block:
                            if self.on_step:
                                await self.on_step({
                                    "task_id": self.task_id,
                                    "status": "running",
                                    "action": "LEGO_BLOCK",
                                    "thought": f"Executing pre-registered logic: {lego_block.name}",
                                    "is_lego": True
                                })

                            # Execute the code stored in steps_json
                            # Context for execution
                            local_scope = {"driver": driver, "credentials": email_creds, "asyncio": asyncio}
                            # Wrap in a callable if it's just a function definition
                            exec(lego_block.steps_json, globals(), local_scope)
                            
                            # Find the function name (assuming one function per block for now)
                            import ast
                            tree = ast.parse(lego_block.steps_json)
                            func_name = [n.name for n in tree.body if isinstance(n, ast.FunctionDef)][0]
                            
                            # Call the function
                            if asyncio.iscoroutinefunction(local_scope[func_name]):
                                await local_scope[func_name](driver, email_creds)
                            else:
                                local_scope[func_name](driver, email_creds)

                            self.history.append({"step": lego_block.name, "action": "lego", "status": "completed"})
                            # UIUX Analysis after Lego block
                            if enable_uiux:
                                await self._trigger_uiux_analysis(driver, f"Lego Block: {lego_block.name}", language=language)
                        else:
                            logger.warning(f"[{self.task_id}] Lego block {lego_id} not found in DB.")
                    except Exception as le:
                        logger.error(f"[{self.task_id}] Lego execution error: {le}")
                        raise le
                    finally:
                        db.close()

                    step_end_rel = asyncio.get_event_loop().time() - execution_start
                    metadata["steps"].append({
                        "action": "lego_block",
                        "lego_id": lego_id,
                        "start_ts": step_start_rel,
                        "end_ts": step_end_rel
                    })
                    continue

                # Case 1: Lego Block (SOAR Registry)
                if isinstance(step, dict) and "action" in step:
                    action_name = step["action"]
                    params = step.get("params", {})
                    thought = step.get("thought", f"Executing {action_name}")
                    
                    logger.info(f"[{self.task_id}] Lego Block {i+1}: {action_name}")
                    
                    if action_name == "core.web.custom_action":
                        # Fallback to Thinker Agent
                        await self._run_dynamic_step(step.get("params", {}).get("goal", goal), i, driver, email_creds, enable_uiux=enable_uiux, language=language)
                    else:
                        # Execute deterministic block via Registry
                        await registry.execute(action_name, driver, **params)

                        # Capture screenshot for live view
                        b64_img = ""
                        try:
                            img_bytes = await driver.get_screenshot()
                            b64_img = base64.b64encode(img_bytes).decode('utf-8')
                        except: pass

                        # Log history
                        self.history.append({"step": action_name, "action": "lego", "element": json.dumps(params)})

                        if self.on_step:
                            await self.on_step({
                                "task_id": self.task_id, 
                                "status": "running", 
                                "action": f"Lego: {action_name}", 
                                "thought": thought,
                                "screenshot": b64_img
                            })
                        
                        # UIUX Analysis after SOAR action
                        if enable_uiux:
                            await self._trigger_uiux_analysis(driver, f"Action: {action_name}", language=language)

                    step_end_rel = asyncio.get_event_loop().time() - execution_start
                    metadata["steps"].append({
                        "action": action_name,
                        "params": params,
                        "start_ts": step_start_rel,
                        "end_ts": step_end_rel
                    })
                    (self.report_dir / "metadata.json").write_text(json.dumps(metadata, indent=2))

                # Case 2: Legacy Strategic Step
                else:
                    step_desc = step if isinstance(step, str) else step.get("description", "")
                    await self._run_dynamic_step(step_desc, i, driver, email_creds, enable_uiux=enable_uiux, language=language)
                    
                    step_end_rel = asyncio.get_event_loop().time() - execution_start
                    metadata["steps"].append({
                        "action": "dynamic",
                        "description": step_desc,
                        "start_ts": step_start_rel,
                        "end_ts": step_end_rel
                    })
                    (self.report_dir / "metadata.json").write_text(json.dumps(metadata, indent=2))

            # Wait for all background UIUX analysis tasks to finish
            if enable_uiux and self.uiux_tasks:
                logger.info(f"[{self.task_id}] Waiting for {len(self.uiux_tasks)} UI/UX analysis tasks to complete...")
                await asyncio.gather(*self.uiux_tasks, return_exceptions=True)
            
            # Save the execution timeline (for Phase 3 synchronized audit)
            timeline_path = self.report_dir / "execution_timeline.json"
            timeline_path.write_text(json.dumps(driver.timeline, indent=2))
            logger.info(f"[{self.task_id}] Execution timeline saved with {len(driver.timeline)} atomic events.")

            # Generate final UIUX report
            if enable_uiux:
                await self.uiux_evaluator.generate_final_report()

            # Stop recording (Fix: Ensure stop is handled with priority)
            logger.info(f"[{self.task_id}] Stopping video recording...")
            stop_res = await driver.run_cmd("record stop")
            logger.info(f"[{self.task_id}] Record stop output: {stop_res}")
            
            # Critical: Give ffmpeg time to wrap up the file
            await asyncio.sleep(2)

            video_local_path = self.report_dir / "execution.webm"
            try:
                # Double check file existence in container before pulling
                check_file = DockerManager.run_command(self.task_id, f"ls -l {video_container_path}")
                if "No such file" in check_file:
                    logger.warning(f"[{self.task_id}] Video file not found at {video_container_path}, searching container...")
                    # Fallback: search for any webm file in /tmp or /app
                    search_res = DockerManager.run_command(self.task_id, "find /tmp /app -name '*.webm' | head -n 1")
                    if search_res.strip():
                        video_container_path = search_res.strip()
                        logger.info(f"[{self.task_id}] Found video at alternative path: {video_container_path}")

                DockerManager.get_file_from_container(self.task_id, video_container_path, video_local_path)
                logger.info(f"[{self.task_id}] Video recorded and pulled to {video_local_path}")
            except Exception as ve:
                logger.warning(f"[{self.task_id}] Failed to pull video: {ve}")

            logger.info(f"[{self.task_id}] Mission complete.")
        except Exception as e:
            logger.error(f"[{self.task_id}] ORCHESTRATION FAILED: {str(e)}", exc_info=True)
            # Ensure video is stopped even on error
            try: await driver.run_cmd("record stop")
            except: pass
            raise e
        finally:
            DockerManager.stop_container(self.task_id)

    async def _run_dynamic_step(self, step_desc: str, step_index: int, driver: PlaywrightDriver, email_creds: Optional[Dict[str, str]] = None, enable_uiux: bool = True, language: str = "English"):
        """Original dynamic execution logic using Thinker/Prosecutor."""
        step_completed = False
        actions_in_step = 0
        MAX_ACTIONS_PER_STEP = 10
        
        while not step_completed and not self.is_stopped:
            if actions_in_step >= MAX_ACTIONS_PER_STEP:
                raise RuntimeError(f"Step {step_index+1} failed to complete within {MAX_ACTIONS_PER_STEP} actions.")
            
            # Perceive
            snapshot = DockerManager.run_command(self.task_id, 'agent-browser snapshot')
            container_img_path = f"/tmp/step_{step_index}_{actions_in_step}.png"
            DockerManager.run_command(self.task_id, f'agent-browser screenshot "{container_img_path}"')
            
            local_img_path = self.report_dir / f"step_{step_index}_{actions_in_step}_pre.png"
            DockerManager.get_file_from_container(self.task_id, container_img_path, local_img_path)
            
            # Think
            decision = await Thinker.call(
                img_bin=local_img_path.read_bytes(),
                step_desc=step_desc,
                feedback="",
                history=self.history,
                knowledge="",
                snapshot=snapshot,
                credentials=email_creds
            )
            
            # Send real-time update to UI
            if self.on_step:
                try:
                    b64_img = base64.b64encode(local_img_path.read_bytes()).decode('utf-8')
                    await self.on_step({
                        "task_id": self.task_id,
                        "status": "running",
                        "action": decision.action,
                        "thought": decision.thought,
                        "screenshot": b64_img
                    })
                except: pass

            if decision.action == "finish":
                step_completed = True
                continue
                
            # Act
            if decision.action == "click":
                await driver.click(decision.element_ref or f"box:{decision.box_2d}")
            elif decision.action == "input":
                await driver.type(decision.element_ref or f"box:{decision.box_2d}", decision.text)
            elif decision.action == "scroll":
                await driver.run_cmd(f"scroll {decision.text or 'down'} 500")
            elif decision.action == "wait":
                await asyncio.sleep(5)
            elif decision.action == "fetch_otp":
                if email_creds and email_creds.get("eu") and email_creds.get("ep"):
                    otp = await fetch_otp_from_email(email_creds["eu"], email_creds["ep"])
                    if otp:
                        await driver.type(decision.element_ref or "input[type='text']", otp)
                    else:
                        logger.warning(f"[{self.task_id}] OTP fetch returned None")
                else:
                    logger.warning(f"[{self.task_id}] OTP requested but no email credentials provided")
            elif decision.action == "error":
                raise RuntimeError(f"AI reported error during step {step_index+1}: {decision.thought}")
            
            # Update history for next iteration
            self.history.append({
                "step": step_desc,
                "action": decision.action,
                "element": decision.element_name or decision.element_ref,
                "thought": decision.thought
            })
            
            # UIUX Analysis after dynamic sub-step action
            if enable_uiux:
                await self._trigger_uiux_analysis(driver, f"Dynamic Action: {decision.action} ({decision.element_name or decision.element_ref})", language=language)

            actions_in_step += 1
            
            # Verify
            DockerManager.run_command(self.task_id, f'agent-browser screenshot "/tmp/verify.png"')
            verify_img_path = self.report_dir / f"verify_{step_index}_{actions_in_step}.png"
            DockerManager.get_file_from_container(self.task_id, "/tmp/verify.png", verify_img_path)
            
            inspection = await Prosecutor.call(verify_img_path.read_bytes(), f"Goal: {step_desc}")
            if inspection.step_completed:
                step_completed = True
        
        if not step_completed:
             raise RuntimeError(f"Step {step_index+1} did not complete successfully.")

