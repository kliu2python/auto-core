from typing import Optional
from pydantic import BaseModel, Field

class FacUserCreateRequest(BaseModel):
    username: str
    password: str
    email: str
    mfa_provider: str = Field("ftc", description="ftc, ftm, or none")
    admin_user: str
    admin_password: str
    fac_ip: str

class ActionResponse(BaseModel):
    success: bool
    message: str
    data: Optional[dict] = None
