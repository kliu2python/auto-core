from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any

class TaskStep(BaseModel):
    step_number: Optional[int] = None
    description: str
    expected_result: Optional[str] = None
    is_lego: Optional[bool] = Field(False, description="Whether this step is a registered block")
    step_type: str = Field("dynamic", description="lego or dynamic")
    lego_id: Optional[str] = Field(None, description="The ID if it's a DB-based block (case_xxx)")
    action_name: Optional[str] = Field(None, description="The name if it's a code-defined block (service.method)")
    params: Optional[Dict[str, Any]] = Field(None, description="Inferred parameters for lego blocks")
    source_refs: Optional[List[str]] = Field(None, description="Knowledge snippets, cases, or config references supporting this step")
    assumptions: Optional[List[str]] = Field(None, description="Unsupported or reviewer-facing assumptions for this step")
    confidence: Optional[float] = Field(None, description="0.0 to 1.0 confidence that this step is grounded in the supplied context")

class StrategicPlan(BaseModel):
    test_case_name: str
    steps: List[TaskStep]

class ActionDecision(BaseModel):
    action: str = Field(..., description="click, input, start_app, wait, scroll, refresh, finish, error")
    element_ref: Optional[str] = Field(None, description="Snapshot reference like @e1")
    box_2d: Optional[List[int]] = Field(None)
    text: Optional[str] = Field(None, description="Text to type OR scroll direction ('up', 'down')")
    element_name: Optional[str] = Field(None)
    point_x: Optional[int] = None
    point_y: Optional[int] = None
    thought: str = Field(..., alias="explanation", description="Detailed reasoning for the action")

class InspectionResult(BaseModel):
    step_completed: bool
    is_loading: bool
    reason: str

class MetaTestCaseSchema(BaseModel):
    id: Optional[int] = None
    name: str
    type: str
    tags: Optional[str] = None
    prereq: Optional[str] = None
    group_id: int
    steps_json: str # Store as JSON string

class ComposedTestCaseSchema(BaseModel):
    id: Optional[str] = None
    name: str
    url: str
    goal: str
    platform: str = "web"
    platform_config: Optional[str] = None
    steps_json: str # Store as JSON string
    creator_id: Optional[int] = None
    group_id: int
