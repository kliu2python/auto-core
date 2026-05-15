from typing import Optional
from pydantic import BaseModel, Field

class LoginRequest(BaseModel):
    username: str
    password: str
    otp: Optional[str] = None

class ActionResponse(BaseModel):
    success: bool
    message: str
    data: Optional[dict] = None
