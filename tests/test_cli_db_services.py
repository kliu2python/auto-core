import asyncio

from app.engine.soar.schemas.db import DbNoRowsRequest, DbRowsContainRequest, DbScalarAssertRequest
from app.engine.soar.schemas.fgt import FgtCliCommandRequest
from app.engine.soar.services.db import DbService
from app.engine.soar.services.fgt import FgtWebService


class FakeDriver:
    pass


def run(coro):
    return asyncio.run(coro)


def test_fgt_cli_output_contains_verification_passes():
    service = FgtWebService(FakeDriver())
    request = FgtCliCommandRequest(
        host="fgt.example",
        username="admin",
        password="secret",
        command="get system status",
        expected_contains=["Version:"],
    )

    result = service._verify_cli_output("Version: FortiGate v7\nSerial-Number: FGT\n", request)

    assert result.success


def test_fgt_cli_output_contains_verification_fails():
    service = FgtWebService(FakeDriver())
    request = FgtCliCommandRequest(
        host="fgt.example",
        username="admin",
        password="secret",
        command="get system status",
        expected_contains=["Serial-Number:"],
    )

    result = service._verify_cli_output("Version: FortiGate v7\n", request)

    assert not result.success
    assert "missing expected text" in result.message


def test_db_assert_scalar_with_sqlite(tmp_path):
    db_path = tmp_path / "ftc.sqlite"
    url = f"sqlite:///{db_path}"
    service = DbService(FakeDriver())

    run(
        service.query(
            DbScalarAssertRequest(
                connection_url=url,
                query="select 1 as token_count",
                expected_value=1,
            )
        )
    )
    result = run(
        service.assert_scalar(
            DbScalarAssertRequest(
                connection_url=url,
                query="select 1 as token_count",
                expected_value=1,
            )
        )
    )

    assert result.success


def test_db_rows_contain_with_sqlite(tmp_path):
    url = f"sqlite:///{tmp_path / 'ftc.sqlite'}"
    service = DbService(FakeDriver())

    result = run(
        service.assert_rows_contain(
            DbRowsContainRequest(
                connection_url=url,
                query="select 'alice' as username, 'active' as status",
                expected_row={"username": "alice", "status": "active"},
            )
        )
    )

    assert result.success


def test_db_rejects_write_query(tmp_path):
    url = f"sqlite:///{tmp_path / 'ftc.sqlite'}"
    service = DbService(FakeDriver())

    result = run(
        service.assert_rows_absent(
            DbNoRowsRequest(
                connection_url=url,
                query="delete from users",
            )
        )
    )

    assert not result.success
    assert "read-only" in result.message or "forbidden" in result.message
