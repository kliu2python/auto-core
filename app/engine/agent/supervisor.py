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

logger = logging.getLogger("Supervisor")
logger.setLevel(logging.INFO)

class StreamingSupervisor:
    def __init__(self, task_id: Optional[str] = None, on_step: Callable = None):
        self.task_id = task_id or f"task_{uuid.uuid4().hex[:8]}"
        self.on_step = on_step
        self.history = []
        self.is_stopped = False
        
        self.report_dir = REPORTS_DIR / self.task_id
        self.report_dir.mkdir(parents=True, exist_ok=True)
        
        logger.info(f"[{self.task_id}] Supervisor (Host Orchestrator) ready.")

    async def run_execution(self, url: str, goal: str, plan: Dict[str, Any], group_id: Optional[int] = None, email_creds: Optional[Dict[str, str]] = None):
        """
        Orchestration Loop:
        FastAPI Host (Brain) <-> Docker Container (Body)
        """
        logger.info(f"[{self.task_id}] Orchestrating mission in Docker: {url}")
        
        # Ensure elements directory exists
        elements_dir = self.report_dir / "elements"
        elements_dir.mkdir(parents=True, exist_ok=True)

        # Save initial metadata
        metadata = {
            "task_id": self.task_id,
            "url": url,
            "goal": goal,
            "group_id": group_id,
            "steps": []
        }

        feedback = "" # For passing data between steps (like OTP)

        try:
            # 1. Start/Ensuring Container
            DockerManager.start_container(self.task_id)
            
            # 2. Initial Open
            DockerManager.run_command(self.task_id, f'agent-browser open "{url}" --ignore-https-errors')
            
            # Prepare Material Index for LLM
            material_idx = ""
            if group_id:
                try:
                    from app.engine.library import LIB_DIR
                    group_path = LIB_DIR / f"group_{group_id}" / "shared"
                    if group_path.exists():
                        mats = [f.stem for f in group_path.glob("*.json")]
                        if mats:
                            material_idx = "Available UI Components in Library:\n- " + "\n- ".join(mats)
                except Exception as e:
                    logger.error(f"Failed to load material index: {e}")

            steps = plan.get("steps", [])
            global_step_counter = 0
            MAX_ACTIONS_PER_TASK = 30
            
            for i, step in enumerate(steps):
                if self.is_stopped: break
                
                logger.info(f"[{self.task_id}] Host processing Plan Step {i+1}: {step['description']}")
                
                step_completed = False
                actions_in_step = 0
                MAX_ACTIONS_PER_STEP = 10

                while not step_completed and not self.is_stopped:
                    # --- Pre-action Health Check ---
                    container_status = DockerManager.run_command(self.task_id, 'echo healthy')
                    if not container_status:
                        # run_command will raise RuntimeError if container is not running, 
                        # but we add this as an extra guard.
                        logger.error(f"[{self.task_id}] Container health check failed before action.")
                        raise RuntimeError("Execution container is unreachable or crashed.")

                    if global_step_counter >= MAX_ACTIONS_PER_TASK:
                        logger.error(f"[{self.task_id}] GLOBAL ACTION LIMIT REACHED ({MAX_ACTIONS_PER_TASK}). Marking task as failed.")
                        raise RuntimeError(f"Global action limit of {MAX_ACTIONS_PER_TASK} reached. The AI might be stuck in a loop.")
                    
                    if actions_in_step >= MAX_ACTIONS_PER_STEP:
                        logger.warning(f"[{self.task_id}] Max actions for plan step {i+1} reached. Forcing next.")
                        step_completed = True
                        continue

                    # 3. Perceive
                    snapshot = DockerManager.run_command(self.task_id, 'agent-browser snapshot')
                    container_img_path = f"/tmp/step_{global_step_counter}.png"
                    DockerManager.run_command(self.task_id, f'agent-browser screenshot "{container_img_path}"')
                    local_img_path = self.report_dir / f"step_{global_step_counter}_pre.png"
                    DockerManager.get_file_from_container(self.task_id, container_img_path, local_img_path)
                    b64_img = base64.b64encode(local_img_path.read_bytes()).decode('utf-8')
                    
                    # 4. Think
                    secure_context = ""
                    if email_creds:
                        secure_context = f"Available Credentials:\n- Product Username: {email_creds.get('u')}\n- Product Password: {email_creds.get('p')}"
                        if email_creds.get('eu'): secure_context += f"\n- Associated OTP Email: {email_creds.get('eu')}"

                    decision = await Thinker.call(
                        img_bin=local_img_path.read_bytes(),
                        step_desc=step['description'],
                        feedback=f"{feedback}\n\n{secure_context}".strip(),
                        history=self.history,
                        material_idx=material_idx, 
                        knowledge="",
                        snapshot=snapshot
                    )
                    
                    feedback = "" 
                    decision_path = self.report_dir / f"step_{global_step_counter}_decision.json"
                    decision_path.write_text(json.dumps(decision.model_dump(), indent=2), encoding="utf-8")
                    
                    if decision.action == "finish":
                        logger.info(f"[{self.task_id}] Step {i+1} completed: {decision.thought}")
                        step_completed = True
                        continue

                    if decision.action == "error":
                        logger.error(f"[{self.task_id}] AI Error: {decision.thought}")
                        raise Exception(f"AI Error: {decision.thought}")

                    # 5. Act
                    logger.info(f"[{self.task_id}] Action {global_step_counter}: {decision.action} on {decision.element_ref or 'coordinates'}")
                    
                    target_box = None
                    crop_rel_path = ""

                    if decision.action == "fetch_otp":
                        if email_creds and email_creds.get("eu") and email_creds.get("ep"):
                            otp_code = fetch_otp_from_email(email_creds["eu"], email_creds["ep"])
                            feedback = f"OTP code: {otp_code}" if otp_code else "Failed to fetch OTP."
                        else: feedback = "No OTP credentials."
                    else:
                        if decision.element_ref and decision.element_ref.startswith("@"):
                            try:
                                box_resp = DockerManager.run_command(self.task_id, f"agent-browser get box {decision.element_ref} --json")
                                box_data = json.loads(box_resp)
                                if box_data.get("success"): target_box = box_data["data"]
                            except: pass

                    if target_box:
                        cx, cy = target_box['x'] + target_box['width']/2, target_box['y'] + target_box['height']/2
                        js_highlight = f"document.getElementById('ai-click-indicator')?.remove(); const h = document.createElement('div'); h.id = 'ai-click-indicator'; h.style.cssText = 'position:fixed; left:{cx}px; top:{cy}px; width:20px; height:20px; background:red; border:3px solid white; border-radius:50%; z-index:2147483647; pointer-events:none; transform:translate(-50%,-50%); box-shadow: 0 0 15px rgba(255,0,0,0.8);'; document.body.appendChild(h);"
                        action_img_path = self.report_dir / f"step_{global_step_counter}_action.png"
                        js_b64 = base64.b64encode(js_highlight.encode('utf-8')).decode('utf-8')
                        DockerManager.run_command(self.task_id, f"agent-browser batch 'eval -b {js_b64}' 'wait 200' 'screenshot /tmp/action.png'")
                        DockerManager.get_file_from_container(self.task_id, "/tmp/action.png", action_img_path)
                        if action_img_path.exists(): b64_img = base64.b64encode(action_img_path.read_bytes()).decode('utf-8')

                        # Crop for report
                        try:
                            m = 5
                            l, t = max(0, target_box['x']-m), max(0, target_box['y']-m)
                            w, h = target_box['width']+2*m, target_box['height']+2*m
                            crop_cmd = f"python3 -c \"from PIL import Image; Image.open('/tmp/step_{global_step_counter}.png').crop(({l}, {t}, {l+w}, {t+h})).save('/tmp/crop.png')\""
                            DockerManager.run_command(self.task_id, crop_cmd)
                            crop_filename = f"step_{global_step_counter}_crop.png"
                            DockerManager.get_file_from_container(self.task_id, "/tmp/crop.png", elements_dir / crop_filename)
                            crop_rel_path = f"elements/{crop_filename}"
                        except: pass

                        if decision.action == "click":
                            # Use the robust high-level click command
                            DockerManager.run_command(self.task_id, f"agent-browser click {decision.element_ref} --wait 500")
                        elif decision.action == "input":
                            # For input, we still focus it first via mouse then fill
                            DockerManager.run_command(self.task_id, f"agent-browser batch 'mouse move {cx} {cy}' 'mouse down left' 'mouse up left' 'fill {decision.element_ref} \"{decision.text}\"' 'wait 500'")
                        
                        cleanup_js = "document.getElementById('ai-click-indicator')?.remove()"
                        cleanup_b64 = base64.b64encode(cleanup_js.encode('utf-8')).decode('utf-8')
                        DockerManager.run_command(self.task_id, f"agent-browser eval -b {cleanup_b64}")
                    
                    elif decision.action == "wait": await asyncio.sleep(5)
                    elif decision.action == "scroll":
                        direction = decision.text if decision.text in ["up", "down"] else "down"
                        amount = 500 if direction == "down" else -500
                        DockerManager.run_command(self.task_id, f"agent-browser scroll {direction} {abs(amount)}")
                    elif decision.action in ["click", "input"]:
                        cmd = f"agent-browser click {decision.element_ref}" if decision.action == "click" else f'agent-browser fill {decision.element_ref} "{decision.text}"'
                        DockerManager.run_command(self.task_id, cmd)

                    # Metadata & Streaming
                    metadata["steps"].append({"description": step['description'], "action": decision.action, "element_name": decision.element_name, "actual_crop_path": crop_rel_path})
                    (self.report_dir / "metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
                    if self.on_step:
                        await self.on_step({"task_id": self.task_id, "status": "running", "action": f"{decision.action} -> {decision.element_name or decision.element_ref or decision.text}", "thought": decision.thought, "plan_step_desc": step['description'], "screenshot": b64_img})
                    
                    self.history.append({"step": step['description'], "action": decision.action, "element": decision.element_name or decision.element_ref or decision.text})
                    global_step_counter += 1
                    actions_in_step += 1

                    # --- Auto-Verification Loop ---
                    # After each action, we can optionally use the Prosecutor to see if the WHOLE mission or just the step is done.
                    # This prevents the 'always running' issue.
                    try:
                        # Pull fresh screenshot for verification
                        DockerManager.run_command(self.task_id, f'agent-browser screenshot "/tmp/verify_{global_step_counter}.png"')
                        verify_img_path = self.report_dir / f"verify_{global_step_counter}.png"
                        DockerManager.get_file_from_container(self.task_id, f"/tmp/verify_{global_step_counter}.png", verify_img_path)
                        
                        # 1. Check if the entire mission goal is achieved
                        # Only allow short-circuiting if we are on the last plan step to ensure final actions (like logout) are performed
                        is_last_step = (i == len(steps) - 1)
                        if is_last_step:
                            inspection = await Prosecutor.call(verify_img_path.read_bytes(), f"Overall Mission Goal: {goal}")
                            if inspection.step_completed:
                                logger.info(f"[{self.task_id}] Prosecutor signaled overall mission completion on final step!")
                                return # Exit success
                        
                        # 2. Check if the current plan step is achieved (if AI didn't signal finish yet)
                        if not step_completed:
                            step_inspection = await Prosecutor.call(verify_img_path.read_bytes(), f"Current Step Goal: {step['description']}")
                            if step_inspection.step_completed:
                                logger.info(f"[{self.task_id}] Prosecutor signaled current step completion.")
                                step_completed = True
                    except Exception as e:
                        logger.error(f"Verification check failed: {e}")


            logger.info(f"[{self.task_id}] Mission complete in container.")
        except Exception as e:
            logger.error(f"[{self.task_id}] ORCHESTRATION FAILED: {str(e)}", exc_info=True)
            raise e
        finally:
            DockerManager.stop_container(self.task_id)
