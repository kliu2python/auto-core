import json
import logging
from typing import List, Dict, Any
from app.core.config import AI_CHAT_MODEL, client, load_prompt
from app.engine.soar.registry import registry
from app.models.schemas import ComposedTestCaseSchema

logger = logging.getLogger("Composer")

class Composer:
    @staticmethod
    async def compose(prompt: str) -> Dict[str, Any]:
        """
        Decomposes a natural language goal into a sequence of Lego blocks.
        """
        available_blocks = registry.get_available_blocks()
        
        system_prompt = load_prompt("composer.md")
        
        # Inject available blocks into context
        blocks_context = json.dumps(available_blocks, indent=2)
        
        try:
            logger.info(f"Composing test case for prompt: {prompt}")
            response = client.beta.chat.completions.parse(
                model=AI_CHAT_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"Available Blocks:\n{blocks_context}\n\nUser Request: {prompt}"}
                ],
                response_format=ComposedTestCaseSchema
            )
            
            composed_case = response.choices[0].message.parsed
            logger.info(f"Successfully composed case: {composed_case.name}")
            return composed_case.model_dump()
            
        except Exception as e:
            logger.error(f"Composition failed: {str(e)}", exc_info=True)
            raise e
