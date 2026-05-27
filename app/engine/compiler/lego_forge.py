import os
import re
import json
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List, Dict, Any
from app.core.config import AI_TEXT_MODEL, client as ai_client

SERVICES_DIR = Path("app/engine/soar/services")
SCHEMAS_DIR = Path("app/engine/soar/schemas")

class ExtractionRequest(BaseModel):
    service_name: str = Field(..., description="Name of the service (e.g., 'fortimail', 'web')")
    action_name: str = Field(..., description="Name of the action (e.g., 'create_local_user')")
    description: str = Field(..., description="Brief description of what this block does")
    steps: List[Dict[str, Any]] = Field(..., description="List of atomic steps (action, params, etc.) extracted from timeline")

class LegoForge:
    @staticmethod
    async def extract_to_code(req: ExtractionRequest) -> dict:
        """
        Uses AI to convert raw execution steps (clicks, types) into a parametrized Python method.
        """
        system_prompt = f"""You are a senior test automation engineer writing Python code for an execution engine.
Your task is to take a raw timeline of browser interactions (clicks, types, etc.) and convert them into a robust, parametrized Python method inside a Service class.

Rules for the generated code:
1. It MUST use the `BaseDriver` interface (e.g., `await self.driver.click(...)`, `await self.driver.type(...)`).
2. It MUST be an asynchronous method.
3. **Locator Selection**: You MUST use the `locator` field from the raw steps. This field contains high-quality selectors (like #id or input[placeholder="..."]). NEVER use values starting with `@e` or the string "element".
4. **Dynamic OTP Handling**: If a step involves entering a 6-digit OTP, generate code that calls `await self.driver.fetch_otp()`.
   - Example: `otp = await self.driver.fetch_otp()`
5. You should infer parameters (like username, password) from the text in the raw steps and define a Pydantic schema for them.
6. Provide ONLY the Python code. No markdown.
7. Include necessary imports: 
   - `from pydantic import BaseModel`
   - `from app.engine.soar.core.driver.base import BaseDriver`

Example output structure:
from pydantic import BaseModel
from app.engine.soar.core.driver.base import BaseDriver

class LoginParams(BaseModel):
    username: str
    password: str

class FicService:
    def __init__(self, driver: BaseDriver):
        self.driver = driver

    async def login(self, params: LoginParams):
        await self.driver.type('input[placeholder="Email"]', params.username)
        await self.driver.click('button:has-text("Next")')
        otp = await self.driver.fetch_otp()
        if otp:
            await self.driver.type('input[name="otp"]', otp)
"""

        user_prompt = f"""Please convert the following execution steps into the Python code for Service '{req.service_name}' and action '{req.action_name}':

Description: {req.description}

Raw Steps:
{json.dumps(req.steps, indent=2)}
"""

        try:
            response = ai_client.chat.completions.create(
                model=AI_TEXT_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.1
            )
            
            raw_code = response.choices[0].message.content.strip()
            
            # Strip markdown formatting
            raw_code = re.sub(r'^```python\n', '', raw_code)
            raw_code = re.sub(r'^```\n', '', raw_code)
            raw_code = re.sub(r'\n```$', '', raw_code)
            raw_code = raw_code.strip()
            
            # Save the file
            SERVICES_DIR.mkdir(parents=True, exist_ok=True)
            target_file = SERVICES_DIR / f"{req.service_name.lower()}.py"
            
            # To avoid overwriting existing logic in this MVP, we create unique files
            if target_file.exists():
                target_file = SERVICES_DIR / f"{req.service_name.lower()}_{req.action_name}.py"
                
            target_file.write_text(raw_code, encoding="utf-8")
            
            return {"status": "success", "file_path": str(target_file), "code": raw_code}

        except Exception as e:
            import traceback
            logger.error(f"Lego Forge failed: {str(e)}\n{traceback.format_exc()}")
            return {"status": "error", "message": str(e)}
