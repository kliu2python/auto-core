import asyncio
import sys
import os

# Add the project root to sys.path
sys.path.append(os.getcwd())

from app.engine.soar.core.mobile.clients import EmulatorCloudClient

async def test():
    client = EmulatorCloudClient()
    print("Checking status...")
    status = await client.get_status()
    print(f"Status: {status}")
    
    if not status:
        print("Dhub API not ready. Aborting.")
        await client.close()
        return

    print("Provisioning emulator (version 14)...")
    try:
        res = await client.provision_and_wait(version="14", timeout=300)
        if res:
            print(f"Successfully provisioned: {res}")
            print(f"Pod Name: {res['pod_name']}")
            print(f"ADB Port: {res['adb_port']}")
            
            print("Deleting emulator...")
            success = await client.delete_emulator(res["pod_name"])
            print(f"Delete result: {success}")
        else:
            print("Failed to provision emulator within timeout.")
    except Exception as e:
        print(f"Error during provisioning: {e}")
    finally:
        await client.close()

if __name__ == "__main__":
    asyncio.run(test())
