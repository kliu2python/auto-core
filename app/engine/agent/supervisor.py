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
from app.engine.docker_executor import DockerManager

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

    async def run_execution(self, url: str, goal: str, plan: Dict[str, Any]):
        """
        Orchestration Loop:
        FastAPI Host (Brain) <-> Docker Container (Body)
        """
        logger.info(f"[{self.task_id}] Orchestrating mission in Docker: {url}")
        
        try:
            # 1. Start/Ensuring Container
            DockerManager.start_container(self.task_id)
            
            # 2. Initial Open
            DockerManager.run_command(self.task_id, f'agent-browser open "{url}" --ignore-https-errors')
            
            steps = plan.get("steps", [])
            for i, step in enumerate(steps):
                if self.is_stopped: break
                
                logger.info(f"[{self.task_id}] Host processing Step {i+1}: {step['description']}")
                
                # 3. Perceive: Get Snapshot and Screenshot from Container
                snapshot = DockerManager.run_command(self.task_id, 'agent-browser snapshot')
                
                # We pull the screenshot file to host for AI processing
                container_img_path = f"/tmp/step_{i}.png"
                DockerManager.run_command(self.task_id, f'agent-browser screenshot "{container_img_path}"')
                
                local_img_path = self.report_dir / f"step_{i}_pre.png"
                DockerManager.get_file_from_container(self.task_id, container_img_path, local_img_path)
                
                b64_img = base64.b64encode(local_img_path.read_bytes()).decode('utf-8')
                
                # 4. Think: Central AI analysis on Host
                decision = await Thinker.call(
                    img_bin=local_img_path.read_bytes(),
                    step_desc=step['description'],
                    feedback="",
                    history=self.history,
                    material_idx="", 
                    knowledge="",
                    snapshot=snapshot
                )
                
                # Save AI reasoning payload
                decision_path = self.report_dir / f"step_{i}_decision.json"
                decision_path.write_text(json.dumps(decision.model_dump(), indent=2), encoding="utf-8")
                
                # 5. Act: Coordinate-Based Physical Action
                logger.info(f"[{self.task_id}] Processing decision: {decision.action} on {decision.element_ref}")
                
                target_box = None
                if decision.element_ref and decision.element_ref.startswith("@"):
                    try:
                        # 5.1 Get Physical Coordinates from Container
                        box_resp = DockerManager.run_command(self.task_id, f"agent-browser get box {decision.element_ref} --json")
                        box_data = json.loads(box_resp)
                        if box_data.get("success"):
                            target_box = box_data["data"]
                            logger.info(f"[{self.task_id}] Physical Box found: {target_box}")
                    except Exception as e:
                        logger.error(f"Coordinate mapping failed: {e}")

                if target_box:
                    # Calculate center point
                    cx, cy = target_box['x'] + target_box['width']/2, target_box['y'] + target_box['height']/2
                    
                    # 5.2 Visual Feedback: Inject Red Dot into Browser DOM
                    js_highlight = f"""
                        (function() {{
                            const h = document.createElement('div');
                            h.id = 'ai-click-indicator';
                            h.style.cssText = 'position:fixed; left:{cx}px; top:{cy}px; width:16px; height:16px; background:rgba(255,0,0,0.7); border:2px solid white; border-radius:50%; z-index:2147483647; pointer-events:none; transform:translate(-50%,-50%); box-shadow: 0 0 10px red;';
                            document.body.appendChild(h);
                        }})();
                    """
                    DockerManager.run_command(self.task_id, f"agent-browser eval '{js_highlight}'")
                    
                    # 5.3 Take "Action Screenshot" (showing the red dot)
                    action_img_path = self.report_dir / f"step_{i}_action.png"
                    DockerManager.run_command(self.task_id, f'agent-browser screenshot "/tmp/action.png"')
                    DockerManager.get_file_from_container(self.task_id, "/tmp/action.png", action_img_path)

                    # 5.4 Crop Element inside Container (using Pillow installed in image)
                    try:
                        m = 5
                        left, top = max(0, target_box['x']-m), max(0, target_box['y']-m)
                        w, h = target_box['width']+2*m, target_box['height']+2*m

                        # Python one-liner to crop inside container
                        crop_cmd = f"python3 -c \"from PIL import Image; Image.open('/tmp/step_{i}.png').crop(({left}, {top}, {left+w}, {top+h})).save('/tmp/crop.png')\""
                        DockerManager.run_command(self.task_id, crop_cmd)

                        # Pull only the cropped image
                        DockerManager.get_file_from_container(self.task_id, "/tmp/crop.png", self.report_dir / f"step_{i}_crop.png")
                    except Exception as e:
                        logger.error(f"In-container cropping failed: {e}")

                    # 5.5 Physical Execution via Mouse Commands
                    if decision.action == "click":
                        # Move -> Down -> Up simulates a physical click
                        DockerManager.run_command(self.task_id, f"agent-browser mouse move {cx} {cy}")
                        DockerManager.run_command(self.task_id, f"agent-browser mouse down left")
                        DockerManager.run_command(self.task_id, f"agent-browser mouse up left")
                    elif decision.action == "input":
                        # For input, we still use fill but we focus it first via mouse
                        DockerManager.run_command(self.task_id, f"agent-browser mouse move {cx} {cy}")
                        DockerManager.run_command(self.task_id, f"agent-browser mouse down left")
                        DockerManager.run_command(self.task_id, f"agent-browser mouse up left")
                        DockerManager.run_command(self.task_id, f'agent-browser fill {decision.element_ref} "{decision.text}"')
                    
                    # Cleanup indicator
                    DockerManager.run_command(self.task_id, "agent-browser eval \"document.getElementById('ai-click-indicator')?.remove()\"")
                
                elif decision.action == "wait":
                    await asyncio.sleep(5)
                else:
                    # Fallback if no box found
                    cmd = f"agent-browser click {decision.element_ref}" if decision.action == "click" else f'agent-browser fill {decision.element_ref} "{decision.text}"'
                    DockerManager.run_command(self.task_id, cmd)

                # 6. Stream: Real-time update via WebSocket
                if self.on_step:
                    await self.on_step({
                        "task_id": self.task_id,
                        "status": "running",
                        "action": f"{decision.action} -> {decision.element_name}",
                        "thought": decision.thought, # Include reasoning
                        "plan_step_desc": step['description'],
                        "screenshot": b64_img
                    })
                
                self.history.append({"step": step['description'], "action": decision.action, "element": decision.element_name})

            logger.info(f"[{self.task_id}] Mission complete in container.")
        except Exception as e:
            logger.error(f"[{self.task_id}] ORCHESTRATION FAILED: {str(e)}", exc_info=True)
            raise e
        finally:
            DockerManager.stop_container(self.task_id)
