import json
import base64
import logging
from app.models.schemas import ActionDecision
from app.core.config import client, load_prompt

# Configure Thinker Logger
logger = logging.getLogger("Thinker")
logger.setLevel(logging.INFO)

class Thinker:
    @staticmethod
    async def call(img_bin, step_desc, feedback, history, banned, knowledge, snapshot, credentials=None):
        if not img_bin:
            raise ValueError("Empty image binary passed to Thinker. Possible screenshot failure.")
        
        b64 = base64.b64encode(img_bin).decode('utf-8')
        
        logger.info(f"[Thinker] Analyzing current screen for step: '{step_desc}'")
        logger.info(f"[Thinker] Context context: {len(history)} previous steps, {len(banned)} banned actions.")
        
        # Format credentials for the prompt if available
        creds_context = "None"
        if credentials:
            # We only pass the main username and password, masking the password slightly for safety in logs but not for the AI
            creds_context = f"Username: {credentials.get('u')}, Password: {credentials.get('p')}"

        # Format history as a readable list of attempts
        history_context = ""
        for i, h in enumerate(history[-5:]):
            status = "SUCCESS" if h.get("success") else f"FAILED: {h.get('error', 'No progress made')}"
            history_context += f"Attempt {i+1}: Action '{h['action']}' on '{h['element']}' -> {status}\n"
        if not history_context: history_context = "No previous actions in this step."

        prompt = load_prompt("thinker.md")\
            .replace("{step_desc}", step_desc)\
            .replace("{feedback}", feedback)\
            .replace("{history}", history_context)\
            .replace("{banned}", json.dumps(banned))\
            .replace("{knowledge}", knowledge)\
            .replace("{snapshot}", snapshot)\
            .replace("{credentials}", creds_context)
        
        try:
            logger.info("[Thinker] Dispatching request to Multimodal AI (fortiai180)...")
            res = client.beta.chat.completions.parse(
                model="fortiai180-multimodal",
                messages=[{"role": "user", "content": [
                    {"type":"text", "text": prompt}, 
                    {"type":"image_url", "image_url":{"url":f"data:image/png;base64,{b64}"}}
                ]}],
                response_format=ActionDecision, 
                temperature=0
            )
            
            decision = res.choices[0].message.parsed
            logger.info(f"[Thinker] AI reasoned response: '{decision.thought}'")
            logger.info(f"[Thinker] Final Decision: ACTION={decision.action}, ELEMENT={decision.element_name}, COORDINATES=({decision.point_x}, {decision.point_y})")
            return decision
            
        except Exception as e:
            logger.error(f"[Thinker] AI INFERENCE FAILED: {str(e)}", exc_info=True)
            raise e
