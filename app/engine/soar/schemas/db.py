from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class ActionResponse(BaseModel):
    """Standardized response for database verification actions."""

    success: bool
    message: str
    data: Optional[dict] = None


class DbQueryRequest(BaseModel):
    """Run a read-only database query for verification."""

    connection_url: str = Field(..., description="SQLAlchemy database URL")
    query: str = Field(..., description="Read-only SQL query")
    parameters: Dict[str, Any] = Field(default_factory=dict, description="Bound query parameters")
    min_rows: Optional[int] = Field(None, description="Minimum expected row count")
    max_rows: Optional[int] = Field(None, description="Maximum expected row count")
    timeout: int = Field(30, description="Query timeout in seconds")


class DbScalarAssertRequest(DbQueryRequest):
    """Assert the first column of the first row."""

    expected_value: Any = Field(..., description="Expected scalar value")


class DbRowsContainRequest(DbQueryRequest):
    """Assert at least one returned row contains the expected key/value pairs."""

    expected_row: Dict[str, Any] = Field(..., description="Expected subset of one row")


class DbNoRowsRequest(DbQueryRequest):
    """Assert that a read-only query returns no rows."""

    pass


class DbMultipleRowsRequest(DbQueryRequest):
    """Assert multiple expected row subsets are present."""

    expected_rows: List[Dict[str, Any]] = Field(..., min_length=1, description="Expected row subsets")
