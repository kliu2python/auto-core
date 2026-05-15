import asyncio
import sys
from app.engine.soar.core.mobile.clients import GADSClient, EmulatorCloudClient

async def test_clients():
    print("--- Testing Mobile Platform Clients ---")
    
    gads = GADSClient()
    print("\nFetching available GADS devices (Public Workspace)...")
    g_devices = await gads.get_available_devices()
    print(f"Found {len(g_devices)} GADS devices.")
    for d in g_devices:
        print(f"  - [{d.platform.upper()}] {d.name} (v{d.version}) UDID: {d.udid} Status: {d.status}")
    await gads.close()

    ec = EmulatorCloudClient()
    print("\nChecking Emulator Cloud Health...")
    is_ready = await ec.get_status()
    print(f"Emulator Cloud Ready: {is_ready}")
    
    print("Fetching active emulators...")
    e_devices = await ec.get_active_emulators()
    print(f"Found {len(e_devices)} active emulators.")
    for d in e_devices:
        print(f"  - [ANDROID] {d.name} (ID: {d.id}) Status: {d.status}")
    await ec.close()

if __name__ == "__main__":
    asyncio.run(test_clients())
