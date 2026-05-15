from typing import Optional
from pydantic import BaseModel, Field

class FgtWebLoginRequest(BaseModel):
    """Request for logging in to FortiGate Web UI"""
    host: str = Field(..., description="FortiGate IP or FQDN")
    username: str = Field(..., description="Admin username")
    password: str = Field(..., description="Admin password")

class FgtAdminCreateRequest(BaseModel):
    """Request for creating a new admin on FortiGate via Web UI"""
    username: str = Field(..., description="New admin username")
    password: str = Field(..., description="New admin password")
    accprofile: str = Field("super_admin", description="Access profile for the new admin")

class ActionResponse(BaseModel):
    """Standardized response for actions"""
    success: bool
    message: str
    data: Optional[dict] = None
