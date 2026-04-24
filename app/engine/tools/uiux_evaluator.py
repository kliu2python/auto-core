import json
import base64
import logging
import asyncio
from pathlib import Path
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from app.core.config import client as ai_client, REPORTS_DIR

logger = logging.getLogger("UIUXEvaluator")

class UIUXFinding(BaseModel):
    dimension: str
    severity: str
    description: str

class UIUXAssessment(BaseModel):
    scores: Dict[str, int]
    total_score: int
    findings: List[UIUXFinding]
    is_ui_acceptable: bool

class UIUXEvaluator:
    """
    Agentic tool that evaluates UI/UX quality of a screenshot using AI.
    Independent of functional testing, serves as a non-blocking verification layer.
    """

    def __init__(self, task_id: str, report_dir: Path):
        self.task_id = task_id
        self.report_dir = report_dir
        self.assessments: List[Dict[str, Any]] = []
        self._lock = asyncio.Lock()

    def _get_system_prompt(self, language: str = "English") -> str:
        # Using double braces {{ }} to escape f-string interpolation for JSON structure
        return f"""You are an elite, dual-role expert: a Principal UI/UX Engineer specialized in Enterprise Security Products, and a critical, observant End-User. 
Your task is to analyze the provided screenshot of a web application and rigorously evaluate its User Interface (UI) and User Experience (UX).

The target localization language for this application is currently: {language}.

### Evaluation Criteria & Weighting (Total: 40 Points)

CRITICAL: If the screenshot displays a browser-level error (e.g., "This site can’t be reached", "DNS_PROBE_FINISHED_NXDOMAIN", "404 Not Found", "Access Denied" at the infrastructure level), you MUST set `is_ui_acceptable` to `false` and set the `total_score` to 0, regardless of how "well-designed" the error page is.

You must score the UI/UX based on the following 6 dimensions. Be extremely strict and analytical.

1. Grammar & Localization (Max: 10 points)
   - Acting as a native speaker of {language}, evaluate if the text on the screen feels natural, professional, and accurate.
   - Deduct significant points for "robotic" machine translations, awkward phrasing, or terminology that is technically incorrect in a security context.
   - Check for inconsistent capitalization, punctuation, or mixing of languages.
   - Identify placeholder text (e.g., "lorem ipsum") or untranslated strings.

2. Occlusion & Visibility (Max: 8 points)
   - Are any interactive elements (buttons, inputs) or crucial text obscured or overlapped?
   - Is any text truncated (e.g., "Submit Form..." where the end is cut off)?

3. Layout & Alignment (Max: 8 points)
   - Are elements aligned consistently (grids, margins, paddings)? 
   - Does the page look cluttered, or is there adequate whitespace? 

4. Color Scheme & Contrast (Max: 4 points)
   - Is the contrast ratio sufficient for readability?
   - Do the colors convey the right meaning? (e.g., Red for destructive/error).

5. Security Domain Professionalism & Ethics (Max: 5 points)
   - Does this UI look like a trustworthy, enterprise-grade security product?
   - Are error messages helpful without exposing sensitive internal system data?

6. Clarity & Usability Feedback (Max: 5 points)
   - Is it immediately obvious what the user can do on this screen?
   - If a process is ongoing, is there clear indication (loading spinners)?

### Output Format Instruction

You MUST return your analysis EXACTLY in the following JSON format. Do not include markdown blocks like ```json.

{{
  "scores": {{
    "grammar_and_localization": <int 0-10>,
    "occlusion_and_visibility": <int 0-8>,
    "layout_and_alignment": <int 0-8>,
    "color_scheme_and_contrast": <int 0-4>,
    "security_domain_and_ethics": <int 0-5>,
    "clarity_and_feedback": <int 0-5>
  }},
  "total_score": <int 0-40>,
  "findings": [
    {{
      "dimension": "<Criteria Name>",
      "severity": "<Low | Medium | High | Critical>",
      "description": "<Detailed explanation as a native speaker or UI expert>"
    }}
  ],
  "is_ui_acceptable": <boolean>
}}
"""

    async def analyze(self, screenshot_bytes: bytes, action_desc: str, url: str, language: str = "English"):
        if not screenshot_bytes:
            logger.warning(f"[{self.task_id}] UI/UX scan skipped: Empty screenshot bytes.")
            return

        try:
            b64_image = base64.b64encode(screenshot_bytes).decode('utf-8')
            prompt = f"Analyze UI/UX after action: '{action_desc}' on URL: '{url}'."
            
            response = await asyncio.to_thread(
                ai_client.chat.completions.create,
                model="fortiai180-multimodal",
                messages=[
                    {"role": "system", "content": self._get_system_prompt(language)},
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {
                                "type": "image_url",
                                "image_url": {"url": f"data:image/png;base64,{b64_image}"}
                            }
                        ]
                    }
                ],
                temperature=0.0,
                response_format={"type": "json_object"}
            )
            
            result_text = response.choices[0].message.content
            assessment_data = json.loads(result_text)
            assessment_data["action"] = action_desc
            assessment_data["url"] = url
            
            async with self._lock:
                self.assessments.append(assessment_data)
                
            logger.info(f"[{self.task_id}] UI/UX evaluated. Score: {assessment_data.get('total_score')}/40")
        except Exception as e:
            logger.error(f"[{self.task_id}] UI/UX Analysis failed: {e}")

    async def generate_final_report(self):
        if not self.assessments: return
        report_path = self.report_dir / "ui_verification_report.md"
        total_steps = len(self.assessments)
        avg_score = sum(a["total_score"] for a in self.assessments) / total_steps
        failed_steps = [a for a in self.assessments if not a["is_ui_acceptable"]]
        
        status = "PASS" if not failed_steps and avg_score >= 30 else "WARNING"
        if any(f for a in failed_steps for f in a["findings"] if f["severity"] == "Critical"):
            status = "FAIL"

        md = f"# UI Verification Report\n**Task ID:** {self.task_id}\n**Overall Status:** {status}\n**Average Score:** {avg_score:.2f} / 40\n"
        md += "## Detailed Findings\n"
        for i, a in enumerate(self.assessments):
            md += f"### Step {i+1}: {a['action']}\n- **Score:** {a['total_score']}/40\n"
            for f in a["findings"]:
                md += f"- **[{f['severity']}]** {f['dimension']}: {f['description']}\n"
        
        report_path.write_text(md, encoding="utf-8")
        json_report_path = self.report_dir / "ui_verification_report.json"
        json_report_path.write_text(json.dumps({"task_id": self.task_id, "status": status, "details": self.assessments}, indent=2))
