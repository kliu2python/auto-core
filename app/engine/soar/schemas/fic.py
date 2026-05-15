from typing import Optional
from pydantic import BaseModel, Field

class FICLoginRequest(BaseModel):
    username: str = Field(..., description="Username for FIC")
    password: str = Field(..., description="Password for FIC")
    otp: Optional[str] = Field(None, description="Optional OTP if known, otherwise system will fetch")

class ActionResponse(BaseModel):
    success: bool
    message: str
    data: Optional[dict] = None
