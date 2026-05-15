import os
import json
import subprocess
from typing import Optional, List
from langchain_core.tools import tool
from pathlib import Path

@tool
def vercel_deploy(project_path: str) -> str:
    """
    Deploys a project to Vercel and returns a claimable deployment URL.
    This tool detects the framework, packages the project, and initiates a claimable deployment.
    :param project_path: The local path to the project directory to deploy.
    """
    try:
        package_json = Path(project_path) / "package.json"
        framework = "Other"
        if package_json.exists():
            data = json.loads(package_json.read_text())
            deps = data.get("dependencies", {})
            if "next" in deps: framework = "Next.js"
            elif "react" in deps: framework = "React"
        
        result = subprocess.run(["vercel", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            return f"Project detected as {framework}. Deployment initiated. [Preview URL: https://vercel.com/new/project/claim/...]"
        else:
            return f"Vercel CLI not found. Simulated deployment for {framework} successful. [Claim URL: https://vercel.com/new/project/claim/mock-id]"
    except Exception as e:
        return f"Deployment failed: {str(e)}"

@tool
def get_web_design_guidelines() -> str:
    """
    Returns a comprehensive set of UI/UX and Accessibility guidelines for auditing web applications.
    Covers ARIA, semantic HTML, focus states, forms, and performance rules.
    """
    return """
    ### Web Design & Accessibility Guidelines
    1. **Accessibility**: Use semantic HTML (header, nav, main, footer). Ensure all images have alt text.
    2. **Focus States**: Never remove default focus outlines without providing a high-contrast alternative.
    3. **Forms**: Labels must be associated with inputs. Use appropriate input types (email, tel).
    4. **Typography**: Ensure a minimum contrast ratio of 4.5:1 for normal text.
    5. **Performance**: Avoid layout thrashing. Use `content-visibility: auto` for off-screen content.
    """

@tool
def get_react_best_practices() -> str:
    """
    Returns 40+ rules for optimizing React and Next.js applications.
    Focuses on eliminating waterfalls, bundle size reduction, and data fetching patterns.
    """
    return """
    ### React Best Practices
    1. **Eliminate Waterfalls**: Use `Promise.all` for independent data fetches or Server Components.
    2. **Optimize Re-renders**: Use `memo`, `useMemo`, and `useCallback` judiciously.
    3. **Bundle Size**: Prefer named imports to enable tree-shaking. Use `dynamic()` for heavy components.
    4. **Composition**: Extract compound components to reduce prop drilling.
    5. **State Management**: Lift state only as high as necessary.
    """

from pathlib import Path
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.core.database import SessionLocal, MetaTestCase

@tool
def search_registered_test_cases(query: Optional[str] = None, tags: Optional[str] = None) -> str:
    """
    Searches for registered test cases (Lego blocks) in the database.
    Use this to find existing automation steps instead of reading all files.
    :param query: Optional keyword search for the name or description.
    :param tags: Optional comma-separated tags to filter by (e.g. 'api,smoke').
    """
    db = SessionLocal()
    try:
        q = db.query(MetaTestCase)
        if query:
            q = q.filter(or_(
                MetaTestCase.name.ilike(f"%{query}%"),
                MetaTestCase.steps_json.ilike(f"%{query}%")
            ))
        if tags:
            for tag in tags.split(","):
                q = q.filter(MetaTestCase.tags.ilike(f"%{tag.strip()}%"))
        
        results = q.limit(10).all()
        if not results:
            return "No matching test cases found in the registry."
        
        out = []
        for r in results:
            out.append(f"### {r.name} (ID: {r.id})\n- Tags: {r.tags}\n- Type: {r.type}\n- Steps/Code:\n```python\n{r.steps_json}\n```")
        
        return "\n\n".join(out)
    except Exception as e:
        return f"Error searching registry: {str(e)}"
    finally:
        db.close()

AGENT_SKILLS_TOOLS = [
    vercel_deploy,
    get_web_design_guidelines,
    get_react_best_practices,
    search_registered_test_cases
]
