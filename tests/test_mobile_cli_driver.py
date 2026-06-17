import asyncio

from app.engine.soar.core.driver.mobile_cli_driver import MobileCLIDriver
from app.engine.docker_executor import DockerManager


def test_connect_selects_device_by_id(monkeypatch):
    commands = []

    async def fake_run_cmd(self, cmd):
        commands.append(cmd)
        return "ok"

    monkeypatch.setattr(MobileCLIDriver, "run_cmd", fake_run_cmd)
    driver = MobileCLIDriver("task_mobile_cli")

    asyncio.run(
        driver.connect(
            {
                "api_url": "https://devicehub.qa.fortinet-us.com",
                "server_url": "https://devicehub.qa.fortinet-us.com/grid",
                "platform": "ios",
                "device_id": "1",
                "owner": "agent-1",
                "pool": "gads",
                "provider": "gads",
            }
        )
    )

    assert "use 1" in commands
    assert "claim" in commands
    assert not any("--device" in command for command in commands)
    assert not any("--owner" in command for command in commands)
    assert not any("--pool" in command for command in commands)
    assert not any("--provider" in command for command in commands)
    assert not any("--udid 1" in command for command in commands)
    assert not any(command.startswith("profile ") for command in commands)
    assert not any(command.startswith("connection set") for command in commands)


def test_connect_requires_device_id(monkeypatch):
    async def fake_run_cmd(self, cmd):
        return "ok"

    monkeypatch.setattr(MobileCLIDriver, "run_cmd", fake_run_cmd)
    driver = MobileCLIDriver("task_mobile_cli")

    try:
        asyncio.run(driver.connect({"api_url": "https://devicehub.qa.fortinet-us.com"}))
    except RuntimeError as exc:
        assert "device ID/UDID is required" in str(exc)
    else:
        raise AssertionError("connect() should fail when no mobile device ID is provided")


def test_start_recording_uses_agent_mobile_record(monkeypatch):
    commands = []

    async def fake_run_cmd(self, cmd):
        commands.append(cmd)
        return '{"ok": true}'

    monkeypatch.setattr(MobileCLIDriver, "run_cmd", fake_run_cmd)
    driver = MobileCLIDriver("task_mobile_cli")

    asyncio.run(driver.start_recording())

    assert commands == ["record start"]


def test_stop_recording_saves_execution_mp4(monkeypatch, tmp_path):
    shell_commands = []
    driver = MobileCLIDriver("task_mobile_cli")
    driver.report_dir = tmp_path

    def fake_run_command_ex(task_id, cmd, env=None):
        shell_commands.append(cmd)
        return 0, "Downloaded recording to: ./recording.mp4"

    def fake_run_command(task_id, cmd, env=None):
        shell_commands.append(cmd)
        (tmp_path / "execution.mp4").write_bytes(b"mp4")
        return ""

    monkeypatch.setattr(DockerManager, "run_command_ex", fake_run_command_ex)
    monkeypatch.setattr(DockerManager, "run_command", fake_run_command)

    saved_path = asyncio.run(driver.stop_recording())

    assert saved_path == tmp_path / "execution.mp4"
    assert shell_commands[0] == "cd /app/reports/task_mobile_cli && agent-mobile record stop"
    assert "recording.mp4" in shell_commands[1]
    assert "execution.mp4" in shell_commands[1]
    assert "ffmpeg" in shell_commands[1]
    assert "libx264" in shell_commands[1]
    assert "yuv420p" in shell_commands[1]
