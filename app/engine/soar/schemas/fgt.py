from typing import List, Literal, Optional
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

class FgtCliRequest(BaseModel):
    """Base FortiGate CLI connection request."""
    host: str = Field(..., description="FortiGate IP or FQDN")
    username: str = Field(..., description="CLI username")
    password: str = Field(..., description="CLI password")
    protocol: Literal["ssh", "telnet"] = Field("ssh", description="CLI transport")
    port: Optional[int] = Field(None, description="Override transport port")
    timeout: int = Field(30, description="Connection and command timeout in seconds")

class FgtCliCommandRequest(FgtCliRequest):
    """Run one FortiGate CLI command and optionally verify output."""
    command: str = Field(..., description="FortiGate CLI command")
    expected_contains: List[str] = Field(default_factory=list, description="Required substrings")
    expected_not_contains: List[str] = Field(default_factory=list, description="Forbidden substrings")
    expected_regex: Optional[str] = Field(None, description="Required regex match")

class FgtCliBatchRequest(FgtCliRequest):
    """Run multiple FortiGate CLI commands."""
    commands: List[str] = Field(..., min_length=1, description="Ordered CLI commands")
    stop_on_failure: bool = Field(True, description="Stop after the first failed assertion")

class FgtCliConfigRequest(FgtCliRequest):
    """Apply a FortiGate CLI configuration script."""
    commands: List[str] = Field(..., min_length=1, description="Ordered config commands")
    verify_commands: List[str] = Field(default_factory=list, description="Commands to run after config")

class FgtCliNamedObjectRequest(FgtCliRequest):
    """Inspect one named FortiGate object."""
    name: str = Field(..., description="Object name")

class FgtCliPingRequest(FgtCliRequest):
    """Run FortiGate execute ping."""
    target: str = Field(..., description="Ping target")
    count: int = Field(4, description="Ping count")
    expect_success: bool = Field(True, description="Require successful ping output")

class FgtCliRouteLookupRequest(FgtCliRequest):
    """Run FortiGate route lookup."""
    destination: str = Field(..., description="Destination IP or prefix")

class ActionResponse(BaseModel):
    """Standardized response for actions"""
    success: bool
    message: str
    data: Optional[dict] = None
