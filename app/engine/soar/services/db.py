import asyncio
import logging
import re
from typing import Any, Dict, List

from app.engine.soar.core.driver.base import BaseDriver
from app.engine.soar.schemas.db import (
    ActionResponse,
    DbMultipleRowsRequest,
    DbNoRowsRequest,
    DbQueryRequest,
    DbRowsContainRequest,
    DbScalarAssertRequest,
)

logger = logging.getLogger("DbVerificationService")

READ_ONLY_PATTERN = re.compile(r"^\s*(select|with|show|describe|desc|explain)\b", re.IGNORECASE)
FORBIDDEN_PATTERN = re.compile(
    r"\b(insert|update|delete|merge|drop|alter|truncate|create|replace|grant|revoke|call|exec)\b",
    re.IGNORECASE,
)


class DbService:
    """
    Database verification blocks for backend state assertions.
    """

    def __init__(self, driver: BaseDriver):
        self.driver = driver

    async def query(self, request: DbQueryRequest) -> ActionResponse:
        try:
            rows = await self._run_query(request)
            check = self._verify_row_count(rows, request)
            if not check.success:
                check.data = {"rows": rows}
                return check
            return ActionResponse(success=True, message="DB query verified", data={"rows": rows, "row_count": len(rows)})
        except Exception as e:
            logger.error("DB query verification failed: %s", e)
            return ActionResponse(success=False, message=str(e))

    async def assert_scalar(self, request: DbScalarAssertRequest) -> ActionResponse:
        try:
            rows = await self._run_query(request)
            if not rows:
                return ActionResponse(success=False, message="DB query returned no rows", data={"rows": rows})
            first_row = rows[0]
            value = next(iter(first_row.values())) if first_row else None
            if value != request.expected_value:
                return ActionResponse(
                    success=False,
                    message=f"DB scalar mismatch: expected {request.expected_value!r}, got {value!r}",
                    data={"rows": rows, "actual": value},
                )
            return ActionResponse(success=True, message="DB scalar verified", data={"actual": value, "rows": rows})
        except Exception as e:
            return ActionResponse(success=False, message=str(e))

    async def assert_rows_contain(self, request: DbRowsContainRequest) -> ActionResponse:
        try:
            rows = await self._run_query(request)
            if not self._contains_row(rows, request.expected_row):
                return ActionResponse(
                    success=False,
                    message="DB rows did not contain expected row subset",
                    data={"expected_row": request.expected_row, "rows": rows},
                )
            return ActionResponse(success=True, message="DB row verified", data={"rows": rows})
        except Exception as e:
            return ActionResponse(success=False, message=str(e))

    async def assert_rows_absent(self, request: DbNoRowsRequest) -> ActionResponse:
        try:
            rows = await self._run_query(request)
            if rows:
                return ActionResponse(success=False, message=f"DB query returned {len(rows)} unexpected rows", data={"rows": rows})
            return ActionResponse(success=True, message="DB returned no rows")
        except Exception as e:
            return ActionResponse(success=False, message=str(e))

    async def assert_multiple_rows(self, request: DbMultipleRowsRequest) -> ActionResponse:
        try:
            rows = await self._run_query(request)
            missing = [expected for expected in request.expected_rows if not self._contains_row(rows, expected)]
            if missing:
                return ActionResponse(success=False, message="DB missing expected row subsets", data={"missing": missing, "rows": rows})
            return ActionResponse(success=True, message="DB rows verified", data={"rows": rows})
        except Exception as e:
            return ActionResponse(success=False, message=str(e))

    async def _run_query(self, request: DbQueryRequest) -> List[Dict[str, Any]]:
        self._validate_read_only(request.query)
        return await asyncio.to_thread(self._run_query_sync, request)

    def _run_query_sync(self, request: DbQueryRequest) -> List[Dict[str, Any]]:
        try:
            from sqlalchemy import create_engine, text
        except ImportError as exc:
            raise RuntimeError("DB verification blocks require the 'sqlalchemy' package") from exc

        engine = create_engine(request.connection_url, pool_pre_ping=True)
        try:
            with engine.connect() as conn:
                result = conn.execute(text(request.query), request.parameters)
                rows = [dict(row._mapping) for row in result.fetchall()]
                return rows
        finally:
            engine.dispose()

    def _validate_read_only(self, query: str) -> None:
        if not READ_ONLY_PATTERN.search(query):
            raise ValueError("Only read-only DB verification queries are allowed")
        if FORBIDDEN_PATTERN.search(query):
            raise ValueError("DB verification query contains a forbidden write/control keyword")

    def _verify_row_count(self, rows: List[Dict[str, Any]], request: DbQueryRequest) -> ActionResponse:
        if request.min_rows is not None and len(rows) < request.min_rows:
            return ActionResponse(success=False, message=f"Expected at least {request.min_rows} rows, got {len(rows)}")
        if request.max_rows is not None and len(rows) > request.max_rows:
            return ActionResponse(success=False, message=f"Expected at most {request.max_rows} rows, got {len(rows)}")
        return ActionResponse(success=True, message="Row count verified")

    def _contains_row(self, rows: List[Dict[str, Any]], expected: Dict[str, Any]) -> bool:
        for row in rows:
            if all(row.get(key) == value for key, value in expected.items()):
                return True
        return False
