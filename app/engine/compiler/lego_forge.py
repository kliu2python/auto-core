import os
import re
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List, Dict, Any
from app.core.config import client as ai_client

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
3. You MUST use the `locator` field from the raw steps as the selector. DO NOT use `original_ref` or values starting with `@e`.
4. You should infer parameters (like username, password) from the hardcoded text in the raw steps.
5. Provide ONLY the Python code. No markdown formatting.
6. The code must include the necessary imports (BaseModel from pydantic, BaseDriver).
7. Ensure the class name corresponds to the service_name (e.g., if service_name='fortimail', class name='FortimailService').

Example output structure:
from pydantic import BaseModel
from app.engine.soar.core.driver.base import BaseDriver

class {req.action_name.capitalize()}Params(BaseModel):
    username: str
    password: str

class {req.service_name.capitalize()}Service:
    \"\"\"Generated Service\"\"\"
    def __init__(self, driver: BaseDriver):
        self.driver = driver

    async def {req.action_name}(self, params: {req.action_name.capitalize()}Params):
        await self.driver.type("input#user", params.username)
        await self.driver.type("input#pass", params.password)
        await self.driver.click("button#submit")
"""

        user_prompt = f"""Please convert the following execution steps into the Python code for Service '{req.service_name}' and action '{req.action_name}':

Description: {req.description}

Raw Steps:
{req.steps}
"""

        try:
            # Note: Because the user prompt instructs to NOT use markdown blocks, we assume raw output.
            # But AI often ignores it, so we'll strip markdown blocks if present.
            response = ai_client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.1
            )
            
            raw_code = response.choices[0].message.content.strip()
            
            # Strip markdown formatting if the AI still included it
            if raw_code.startswith("```python"):
                raw_code = raw_code[9:]
            elif raw_code.startswith("```"):
                raw_code = raw_code[3:]
            if raw_code.endswith("```"):
                raw_code = raw_code[:-3]
                
            raw_code = raw_code.strip()
            
            # Save the file
            target_file = SERVICES_DIR / f"{req.service_name.lower()}.py"
            
            # Simple approach: If the file doesn't exist, write it. 
            # If it does, we should ideally append the method and schema, but for this MVP, 
            # we'll create a new file with a dynamic name if it exists to avoid complex AST parsing.
            if target_file.exists():
                target_file = SERVICES_DIR / f"{req.service_name.lower()}_{req.action_name}.py"
                
            target_file.write_text(raw_code, encoding="utf-8")
            
            return {"status": "success", "file_path": str(target_file), "code": raw_code}

        except Exception as e:
            return {"status": "error", "message": str(e)}
