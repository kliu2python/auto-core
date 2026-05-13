from __future__ import annotations
import typer
from rich.console import Console

from agent_mobile_cli.state import load_config, save_config, load_context, save_context, load_snapshot, save_snapshot
from agent_mobile_cli.context_helpers import require_context, build_client
from agent_mobile_cli.render import print_json, print_devices, print_claims, print_workers, print_snapshot_text, print_doctor
from agent_mobile_cli.errors import AgentMobileError, ConfigError, ContextError, RemoteApiError, SnapshotError

app = typer.Typer(help="Remote CLI for centralized mobile-agent platform.")
config_app = typer.Typer(help="Manage CLI config.")
profile_app = typer.Typer(help="Manage CLI profiles.")
connection_app = typer.Typer(help="Manage default remote connection settings.")
app.add_typer(config_app, name="config")
app.add_typer(profile_app, name="profile")
app.add_typer(connection_app, name="connection")
console = Console()

def _ctx():
    return require_context()

def _maybe_json(data, as_json: bool):
    if as_json:
        print_json(data)
        raise typer.Exit()

def _connection_from_context(ctx: dict):
    conn = ctx.get("connection") or {}
    server_url = conn.get("server_url")
    platform = conn.get("platform")
    udid = conn.get("udid")
    automation_name = conn.get("automation_name") or (
        "XCUITest" if str(platform).lower() == "ios" else "UiAutomator2"
    )
    extra_capabilities = conn.get("extra_capabilities") or {}

    if not server_url or not platform or not udid:
        raise ContextError(
            "Connection defaults are incomplete. Run: agent-mobile connection set --server-url ... --platform ... --udid ..."
        )

    capabilities = {
        "platformName": platform,
        "appium:automationName": automation_name,
        "appium:udid": udid,
    }
    capabilities.update(extra_capabilities)

    return {
        "server_url": server_url,
        "capabilities": capabilities,
    }

def _submit_and_wait(task_type: str, payload: dict, timeout_s: float = 60.0, priority: int = 100, required_worker_labels: list[str] | None = None, max_attempts: int = 3, retry_backoff_s: int = 5):
    client = build_client()
    ctx = _ctx()
    task = client.submit_task(
        owner_id=ctx["owner_id"],
        pool_id=ctx["pool_id"],
        provider=ctx["provider"],
        provider_device_id=ctx["provider_device_id"],
        task_type=task_type,
        payload=payload,
        priority=priority,
        required_worker_labels=required_worker_labels,
        max_attempts=max_attempts,
        retry_backoff_s=retry_backoff_s,
    )
    finished = client.wait_for_task(task["id"], timeout_s=timeout_s)
    return finished

@config_app.command("set-api")
def set_api(url: str):
    cfg = load_config()
    cfg["api_base_url"] = url.rstrip("/")
    save_config(cfg)
    console.print(f"Saved API base URL: {cfg['api_base_url']}")

@config_app.command("set-token")
def set_token(token: str):
    cfg = load_config()
    cfg["auth_token"] = token
    save_config(cfg)
    console.print("Saved auth token.")

@config_app.command("clear-token")
def clear_token():
    cfg = load_config()
    cfg["auth_token"] = ""
    save_config(cfg)
    console.print("Cleared auth token.")

@config_app.command("show")
def show_config(json_out: bool = typer.Option(False, "--json")):
    data = load_config()
    _maybe_json(data, json_out)
    print_json(data)

@profile_app.command("create")
def profile_create(name: str, api: str = typer.Option(..., "--api"), token: str = typer.Option("", "--token")):
    cfg = load_config()
    cfg.setdefault("profiles", {})
    cfg["profiles"][name] = {"api_base_url": api.rstrip("/"), "auth_token": token}
    if not cfg.get("current_profile"):
        cfg["current_profile"] = name
        cfg["api_base_url"] = api.rstrip("/")
        cfg["auth_token"] = token
    save_config(cfg)
    console.print(f"Saved profile: {name}")

@profile_app.command("use")
def profile_use(name: str):
    cfg = load_config()
    prof = cfg.get("profiles", {}).get(name)
    if not prof:
        raise typer.BadParameter(f"Profile not found: {name}")
    cfg["current_profile"] = name
    cfg["api_base_url"] = prof.get("api_base_url", "")
    cfg["auth_token"] = prof.get("auth_token", "")
    save_config(cfg)
    console.print(f"Using profile: {name}")

@profile_app.command("list")
def profile_list(json_out: bool = typer.Option(False, "--json")):
    cfg = load_config()
    data = {
        "current_profile": cfg.get("current_profile", ""),
        "profiles": cfg.get("profiles", {}),
    }
    _maybe_json(data, json_out)
    print_json(data)

@profile_app.command("show")
def profile_show(json_out: bool = typer.Option(False, "--json")):
    cfg = load_config()
    current = cfg.get("current_profile", "")
    prof = cfg.get("profiles", {}).get(current, {}) if current else {}
    data = {"current_profile": current, "profile": prof}
    _maybe_json(data, json_out)
    print_json(data)

@app.command("use")
def use_context(
    owner: str = typer.Option(..., "--owner"),
    pool: str = typer.Option(..., "--pool"),
    provider: str = typer.Option(..., "--provider"),
    device: str = typer.Option(..., "--device"),
):
    ctx = load_context()
    ctx["owner_id"] = owner
    ctx["pool_id"] = pool
    ctx["provider"] = provider
    ctx["provider_device_id"] = device
    save_context(ctx)
    console.print("Saved current context.")

@app.command("current")
def current(json_out: bool = typer.Option(False, "--json")):
    data = load_context()
    _maybe_json(data, json_out)
    print_json(data)

@connection_app.command("set")
def connection_set(
    server_url: str = typer.Option(..., "--server-url"),
    platform: str = typer.Option(..., "--platform"),
    udid: str = typer.Option(..., "--udid"),
    automation_name: str = typer.Option(None, "--automation-name"),
    cap: list[str] = typer.Option(None, "--cap"),
):
    ctx = load_context()
    if automation_name is None:
        automation_name = "XCUITest" if platform.lower() == "ios" else "UiAutomator2"

    extra_capabilities = {}
    for item in cap or []:
        if "=" not in item:
            raise typer.BadParameter(f"Invalid --cap value: {item}. Use key=value")
        k, v = item.split("=", 1)
        extra_capabilities[k] = v

    ctx["connection"] = {
        "server_url": server_url,
        "platform": platform,
        "udid": udid,
        "automation_name": automation_name,
        "extra_capabilities": extra_capabilities,
    }
    save_context(ctx)
    console.print("Saved default connection settings.")

@connection_app.command("show")
def connection_show(json_out: bool = typer.Option(False, "--json")):
    data = {"connection": load_context().get("connection", {})}
    _maybe_json(data, json_out)
    print_json(data)

@connection_app.command("clear")
def connection_clear():
    ctx = load_context()
    ctx["connection"] = {}
    save_context(ctx)
    console.print("Cleared default connection settings.")

@app.command("doctor")
def doctor(json_out: bool = typer.Option(False, "--json")):
    results = {}
    cfg = load_config()
    api = cfg.get("api_base_url", "")
    results["api_base_url"] = {"status": "ok" if api else "missing", "detail": api or "not configured"}
    try:
        client = build_client()
        health = client.healthz()
        results["api_health"] = {"status": "ok", "detail": health}
    except Exception as exc:
        results["api_health"] = {"status": "error", "detail": str(exc)}
        data = {"doctor": results}
        _maybe_json(data, json_out)
        print_doctor(results)
        raise typer.Exit()

    ctx = load_context()
    required = ["owner_id", "pool_id", "provider", "provider_device_id"]
    missing = [k for k in required if not ctx.get(k)]
    results["context"] = {"status": "ok" if not missing else "missing", "detail": "complete" if not missing else f"missing: {', '.join(missing)}"}
    results["connection"] = {"status": "ok" if ctx.get("connection") else "missing", "detail": ctx.get("connection") or "not configured"}

    try:
        devices = client.list_devices().get("devices", [])
        matched = [d for d in devices if d.get("pool_id") == ctx.get("pool_id") and d.get("provider") == ctx.get("provider") and d.get("provider_device_id") == ctx.get("provider_device_id")]
        if matched:
            results["device_presence"] = {"status": "ok", "detail": matched[0]}
        else:
            results["device_presence"] = {"status": "warning", "detail": "device not found in current pool listing"}
    except Exception as exc:
        results["device_presence"] = {"status": "error", "detail": str(exc)}

    data = {"doctor": results}
    _maybe_json(data, json_out)
    print_doctor(results)

@app.command("devices")
def devices(json_out: bool = typer.Option(False, "--json")):
    client = build_client()
    data = client.list_devices()
    _maybe_json(data, json_out)
    print_devices(data)

@app.command("workers")
def workers(json_out: bool = typer.Option(False, "--json")):
    client = build_client()
    data = client.list_workers()
    _maybe_json(data, json_out)
    print_workers(data)

@app.command("claims")
def claims(json_out: bool = typer.Option(False, "--json")):
    client = build_client()
    data = client.list_claims()
    _maybe_json(data, json_out)
    print_claims(data)

@app.command("claim")
def claim(
    lease_ttl_s: int = typer.Option(60, "--lease-ttl-s"),
    force: bool = typer.Option(False, "--force"),
    json_out: bool = typer.Option(False, "--json"),
):
    client = build_client()
    ctx = _ctx()
    result = client.claim_device(
        owner_id=ctx["owner_id"],
        pool_id=ctx["pool_id"],
        provider=ctx["provider"],
        provider_device_id=ctx["provider_device_id"],
        lease_ttl_s=lease_ttl_s,
        force=force,
    )
    device = result.get("device") or {}
    claim_info = result.get("claim") or {}
    if device.get("id"):
        ctx["device_id"] = device["id"]
        ctx["claim"] = claim_info
        save_context(ctx)
    _maybe_json(result, json_out)
    print_json(result)

@app.command("heartbeat")
def heartbeat(extend_s: int = typer.Option(60, "--extend-s"), json_out: bool = typer.Option(False, "--json")):
    client = build_client()
    ctx = _ctx()
    device_id = ctx.get("device_id")
    if not device_id:
        raise typer.BadParameter("Current context does not have device_id. Run claim first.")
    result = client.heartbeat_claim(device_id=device_id, owner_id=ctx["owner_id"], extend_s=extend_s)
    _maybe_json(result, json_out)
    print_json(result)

@app.command("release")
def release(json_out: bool = typer.Option(False, "--json")):
    client = build_client()
    ctx = _ctx()
    result = client.release_device(
        owner_id=ctx["owner_id"],
        pool_id=ctx["pool_id"],
        provider=ctx["provider"],
        provider_device_id=ctx["provider_device_id"],
    )
    _maybe_json(result, json_out)
    print_json(result)

@app.command("snapshot")
def snapshot(
    server_url: str = typer.Option(None, "--server-url"),
    platform: str = typer.Option(None, "--platform"),
    udid: str = typer.Option(None, "--udid"),
    automation_name: str = typer.Option(None, "--automation-name"),
    timeout_s: float = typer.Option(60.0, "--timeout-s"),
    worker_label: list[str] = typer.Option(None, "--worker-label"),
    priority: int = typer.Option(100, "--priority"),
    json_out: bool = typer.Option(False, "--json"),
):
    ctx = _ctx()
    if server_url or platform or udid or automation_name:
        if not (server_url and platform and udid):
            raise typer.BadParameter("When overriding connection, provide --server-url, --platform, and --udid together.")
        if automation_name is None:
            automation_name = "XCUITest" if platform.lower() == "ios" else "UiAutomator2"
        connection = {
            "server_url": server_url,
            "capabilities": {
                "platformName": platform,
                "appium:automationName": automation_name,
                "appium:udid": udid,
            },
        }
    else:
        connection = _connection_from_context(ctx)

    payload = {"connection": connection}
    finished = _submit_and_wait("snapshot", payload, timeout_s=timeout_s, required_worker_labels=worker_label or [], priority=priority)
    result_json = finished["result_json"]
    if result_json.get("snapshot"):
        save_snapshot(result_json["snapshot"])
    _maybe_json(result_json, json_out)
    print_snapshot_text(result_json)

@app.command("show")
def show(ref: str, json_out: bool = typer.Option(False, "--json")):
    snap = load_snapshot()
    elements = snap.get("elements", [])
    match = next((e for e in elements if e.get("ref") == ref), None)

    if not match:
        ctx = load_context()
        device_id = ctx.get("device_id")
        if device_id and ctx.get("owner_id"):
            try:
                remote = build_client().get_latest_snapshot(device_id=device_id, owner_id=ctx["owner_id"])
                snapshot_row = remote.get("snapshot", {})
                snapshot_json = snapshot_row.get("snapshot_json") or {}
                if snapshot_json:
                    save_snapshot(snapshot_json)
                    elements = snapshot_json.get("elements", [])
                    match = next((e for e in elements if e.get("ref") == ref), None)
            except Exception:
                pass

    if not match:
        raise typer.BadParameter(f"Ref not found: {ref}. Run snapshot first.")

    _maybe_json(match, json_out)
    print_json(match)

@app.command("tap")
def tap(
    target: str = typer.Argument(None),
    label: str = typer.Option(None, "--label"),
    name: str = typer.Option(None, "--name"),
    text: str = typer.Option(None, "--text"),
    resource_id: str = typer.Option(None, "--resource-id"),
    contains: str = typer.Option(None, "--contains"),
    xpath: str = typer.Option(None, "--xpath"),
    x: int = typer.Option(None, "--x"),
    y: int = typer.Option(None, "--y"),
    timeout_s: float = typer.Option(60.0, "--timeout-s"),
    priority: int = typer.Option(100, "--priority"),
    json_out: bool = typer.Option(False, "--json"),
):
    payload = {}
    if target and target.startswith("@e"):
        payload["ref"] = target
    elif target and target.startswith("//"):
        payload["xpath"] = target
    if label is not None: payload["label"] = label
    if name is not None: payload["name"] = name
    if text is not None: payload["text"] = text
    if resource_id is not None: payload["resource_id"] = resource_id
    if contains is not None: payload["contains"] = contains
    if xpath is not None: payload["xpath"] = xpath
    if x is not None: payload["x"] = x
    if y is not None: payload["y"] = y
    finished = _submit_and_wait("tap", payload, timeout_s=timeout_s, priority=priority)
    _maybe_json(finished["result_json"], json_out)
    print_json(finished["result_json"])

@app.command("type")
def type_text(
    target: str = typer.Argument(None),
    value: str = typer.Argument(...),
    label: str = typer.Option(None, "--label"),
    name: str = typer.Option(None, "--name"),
    text: str = typer.Option(None, "--text"),
    resource_id: str = typer.Option(None, "--resource-id"),
    contains: str = typer.Option(None, "--contains"),
    xpath: str = typer.Option(None, "--xpath"),
    clear_first: bool = typer.Option(False, "--clear-first"),
    timeout_s: float = typer.Option(60.0, "--timeout-s"),
    priority: int = typer.Option(100, "--priority"),
    json_out: bool = typer.Option(False, "--json"),
):
    payload = {"value": value, "clear_first": clear_first}
    if target and target.startswith("@e"):
        payload["ref"] = target
    elif target and target.startswith("//"):
        payload["xpath"] = target
    if label is not None: payload["label"] = label
    if name is not None: payload["name"] = name
    if text is not None: payload["text"] = text
    if resource_id is not None: payload["resource_id"] = resource_id
    if contains is not None: payload["contains"] = contains
    if xpath is not None: payload["xpath"] = xpath
    finished = _submit_and_wait("type_text", payload, timeout_s=timeout_s, priority=priority)
    _maybe_json(finished["result_json"], json_out)
    print_json(finished["result_json"])

@app.command("wait")
def wait_cmd(
    label: str = typer.Option(None, "--label"),
    name: str = typer.Option(None, "--name"),
    text: str = typer.Option(None, "--text"),
    resource_id: str = typer.Option(None, "--resource-id"),
    contains: str = typer.Option(None, "--contains"),
    xpath: str = typer.Option(None, "--xpath"),
    timeout_s: float = typer.Option(15.0, "--timeout-s"),
    interval_s: float = typer.Option(0.5, "--interval-s"),
    priority: int = typer.Option(100, "--priority"),
    json_out: bool = typer.Option(False, "--json"),
):
    payload = {
        "label": label,
        "name": name,
        "text": text,
        "resource_id": resource_id,
        "contains": contains,
        "xpath": xpath,
        "timeout_s": timeout_s,
        "interval_s": interval_s,
    }
    payload = {k: v for k, v in payload.items() if v is not None}
    finished = _submit_and_wait("wait_for_selector", payload, timeout_s=timeout_s + 10, priority=priority)
    _maybe_json(finished["result_json"], json_out)
    print_json(finished["result_json"])

@app.command("scroll")
def scroll_cmd(
    label: str = typer.Option(None, "--label"),
    name: str = typer.Option(None, "--name"),
    text: str = typer.Option(None, "--text"),
    resource_id: str = typer.Option(None, "--resource-id"),
    contains: str = typer.Option(None, "--contains"),
    xpath: str = typer.Option(None, "--xpath"),
    direction: str = typer.Option("down", "--direction"),
    max_swipes: int = typer.Option(8, "--max-swipes"),
    duration_ms: int = typer.Option(350, "--duration-ms"),
    timeout_s: float = typer.Option(60.0, "--timeout-s"),
    priority: int = typer.Option(100, "--priority"),
    json_out: bool = typer.Option(False, "--json"),
):
    payload = {
        "label": label,
        "name": name,
        "text": text,
        "resource_id": resource_id,
        "contains": contains,
        "xpath": xpath,
        "direction": direction,
        "max_swipes": max_swipes,
        "duration_ms": duration_ms,
    }
    payload = {k: v for k, v in payload.items() if v is not None}
    finished = _submit_and_wait("scroll_until_visible", payload, timeout_s=timeout_s, priority=priority)
    _maybe_json(finished["result_json"], json_out)
    print_json(finished["result_json"])

@app.command("screenshot")
def screenshot(
    out: str = typer.Option("./agent-mobile.png", "--out"),
    timeout_s: float = typer.Option(60.0, "--timeout-s"),
    priority: int = typer.Option(100, "--priority"),
    json_out: bool = typer.Option(False, "--json"),
):
    ctx = _ctx()
    connection = _connection_from_context(ctx)

    payload = {
        "connection": connection
    }

    finished = _submit_and_wait("screenshot", payload, timeout_s=timeout_s, priority=priority)

    if json_out:
        print_json(finished["result_json"])
        raise typer.Exit()

    client = build_client()
    task_id = finished["id"]
    client.download_artifact(task_id, out)
    console.print(f"Downloaded screenshot to: {out}")

def main():
    try:
        app()
    except (AgentMobileError, ConfigError, ContextError, RemoteApiError, SnapshotError) as exc:
        console.print(f"[red]Error:[/red] {exc}")
        raise typer.Exit(code=1)
    except Exception as exc:
        console.print(f"[red]Unexpected error:[/red] {exc}")
        raise typer.Exit(code=1)

if __name__ == "__main__":
    main()
