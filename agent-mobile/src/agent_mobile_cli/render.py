from __future__ import annotations
from rich.console import Console
from rich.table import Table
from rich.json import JSON

console = Console()

def print_json(data):
    console.print(JSON.from_data(data))

def print_devices(payload: dict):
    table = Table(title="Devices")
    table.add_column("DB ID")
    table.add_column("Pool")
    table.add_column("Provider")
    table.add_column("Provider Device ID")
    table.add_column("Platform")
    table.add_column("Name")
    table.add_column("Available")
    table.add_column("Owner")
    for d in payload.get("devices", []):
        table.add_row(
            str(d.get("id", "")),
            str(d.get("pool_id", "")),
            str(d.get("provider", "")),
            str(d.get("provider_device_id", "")),
            str(d.get("platform", "")),
            str(d.get("name", "")),
            str(d.get("is_available", "")),
            str(d.get("owner_id", "")),
        )
    console.print(table)

def print_claims(payload: dict):
    table = Table(title="Claims")
    table.add_column("Device ID")
    table.add_column("Owner")
    table.add_column("Pool")
    table.add_column("Provider")
    table.add_column("Provider Device ID")
    table.add_column("Lease Expires At")
    for c in payload.get("claims", []):
        table.add_row(
            str(c.get("device_id", "")),
            str(c.get("owner_id", "")),
            str(c.get("pool_id", "")),
            str(c.get("provider", "")),
            str(c.get("provider_device_id", "")),
            str(c.get("lease_expires_at", "")),
        )
    console.print(table)

def print_workers(payload: dict):
    table = Table(title="Workers")
    table.add_column("Worker ID")
    table.add_column("Labels")
    table.add_column("Heartbeat At")
    for w in payload.get("workers", []):
        table.add_row(
            str(w.get("worker_id", "")),
            str(w.get("labels", "")),
            str(w.get("heartbeat_at", "")),
        )
    console.print(table)

def print_snapshot_text(result_json: dict):
    text = result_json.get("text")
    if text:
        console.print(text)
    else:
        print_json(result_json)

def print_doctor(results: dict):
    table = Table(title="Doctor")
    table.add_column("Check")
    table.add_column("Status")
    table.add_column("Detail")
    for name, item in results.items():
        table.add_row(name, item.get("status", ""), str(item.get("detail", "")))
    console.print(table)
