from app.engine.docker_executor import DockerManager


class FakeContainer:
    status = "running"

    def __init__(self):
        self.commands = []

    def exec_run(self, cmd, environment=None, stream=False):
        self.commands.append((cmd, environment, stream))
        if stream:
            return 0, iter([b"ok"])
        return 0, b"ok"


class FakeDockerClient:
    def __init__(self, container):
        self.container = container
        self.containers = self

    def get(self, name):
        return self.container


def test_run_command_executes_string_commands_through_shell(monkeypatch):
    container = FakeContainer()
    monkeypatch.setattr(
        "app.engine.docker_executor.docker_sdk_client",
        FakeDockerClient(container),
    )

    exit_code, output = DockerManager.run_command_ex(
        "run_754129a5",
        "cd /app/reports/run_754129a5 && python3 /app/scripts/group_1/shared/example.py",
        env={"TASK_ID": "run_754129a5"},
    )

    assert exit_code == 0
    assert output == "ok"
    assert container.commands[0] == (
        [
            "bash",
            "-lc",
            "cd /app/reports/run_754129a5 && python3 /app/scripts/group_1/shared/example.py",
        ],
        {"TASK_ID": "run_754129a5"},
        False,
    )


def test_run_command_stream_executes_string_commands_through_shell(monkeypatch):
    container = FakeContainer()
    monkeypatch.setattr(
        "app.engine.docker_executor.docker_sdk_client",
        FakeDockerClient(container),
    )

    output = list(DockerManager.run_command_stream("run_754129a5", "bash -c 'echo ok'"))

    assert output == [b"ok"]
    assert container.commands[0] == (
        ["bash", "-lc", "bash -c 'echo ok'"],
        None,
        True,
    )
