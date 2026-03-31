import base64
from app.models.schemas import InspectionResult
from app.core.config import client, load_prompt

class Prosecutor:
    @staticmethod
    async def call(img_bin, step_desc):
        b64 = base64.b64encode(img_bin).decode('utf-8')
        prompt = load_prompt("prosecutor.md").replace("{step_desc}", step_desc)
        res = client.beta.chat.completions.parse(
            model="fortiai180-multimodal",
            messages=[{"role": "user", "content": [
                {"type":"text", "text": prompt}, 
                {"type":"image_url", "image_url":{"url":f"data:image/png;base64,{b64}"}}
            ]}],
            response_format=InspectionResult, 
            temperature=0
        )
        return res.choices[0].message.parsed
