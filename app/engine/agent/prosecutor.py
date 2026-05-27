import base64
import logging
from app.models.schemas import InspectionResult
from app.core.config import AI_CHAT_MODEL, client, load_prompt

logger = logging.getLogger("Prosecutor")
logger.setLevel(logging.INFO)

class Prosecutor:
    @staticmethod
    async def call(img_bin, step_desc):
        if not img_bin:
            logger.warning("[Prosecutor] Empty image binary passed. Assuming step not completed.")
            return InspectionResult(step_completed=False, is_loading=False, reason="Empty screenshot")
            
        b64 = base64.b64encode(img_bin).decode('utf-8')
        
        logger.info(f"[Prosecutor] Verifying goal: '{step_desc}'")
        
        prompt = load_prompt("prosecutor.md").replace("{step_desc}", step_desc)
        
        try:
            res = client.beta.chat.completions.parse(
                model=AI_CHAT_MODEL,
                messages=[{"role": "user", "content": [
                    {"type":"text", "text": prompt}, 
                    {"type":"image_url", "image_url":{"url":f"data:image/png;base64,{b64}"}}
                ]}],
                response_format=InspectionResult, 
                temperature=0
            )
            
            inspection = res.choices[0].message.parsed
            logger.info(f"[Prosecutor] Result: completed={inspection.step_completed}, loading={inspection.is_loading}, reason={inspection.reason}")
            return inspection
            
        except Exception as e:
            logger.error(f"[Prosecutor] VERIFICATION FAILED: {str(e)}", exc_info=True)
            # Default to not completed on error to be safe
            return InspectionResult(step_completed=False, is_loading=False, reason=f"Error during verification: {str(e)}")
