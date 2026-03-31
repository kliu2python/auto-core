from typing import TypedDict, Optional
from app.models.schemas import StrategicPlan

class AgentState(TypedDict):
    goal: str
    plan: Optional[StrategicPlan]
