import json
import base64
import logging
from app.models.schemas import ActionDecision
from app.core.config import AI_CHAT_MODEL, client, load_prompt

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
            parts = []
            if credentials.get("u"):
                parts.append(f"Username: {credentials.get('u')}, Password: {credentials.get('p')}")
            if credentials.get("eu"):
                parts.append(f"OTP Email: {credentials.get('eu')}, OTP Email Password: {credentials.get('ep')}, POP3 Server: {credentials.get('pop3') or 'pop.gmail.com'}")
            creds_context = "; ".join(parts) if parts else "None"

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
            logger.info(f"[Thinker] Dispatching request to AI model '{AI_CHAT_MODEL}'...")
            res = client.beta.chat.completions.parse(
                model=AI_CHAT_MODEL,
                messages=[{"role": "user", "content": [
                    {"type":"text", "text": prompt}, 
                    {"type":"image_url", "image_url":{"url":f"data:image/png;base64,{b64}"}}
                ]}],
                response_format=ActionDecision, 
                temperature=0
            )
            
            decision = res.choices[0].message.parsed
            logger.info(f"[Thinker] AI reasoned response: '{decision.thought}'")
            logger.info(
                "[Thinker] Final Decision: ACTION=%s, ELEMENT=%s, REF=%s, TEXT=%s, COORDINATES=(%s, %s)",
                decision.action,
                decision.element_name,
                decision.element_ref,
                decision.text,
                decision.point_x,
                decision.point_y,
            )
            return decision
            
        except Exception as e:
            logger.error(f"[Thinker] AI INFERENCE FAILED: {str(e)}", exc_info=True)
            raise e
