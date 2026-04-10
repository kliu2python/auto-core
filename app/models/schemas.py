from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any

class TaskStep(BaseModel):
    step_number: Optional[int] = None
    description: str
    expected_result: Optional[str] = None

class StrategicPlan(BaseModel):
    test_case_name: str
    steps: List[TaskStep]

class ActionDecision(BaseModel):
    action: str = Field(..., description="click, input, wait, scroll, finish, error")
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
