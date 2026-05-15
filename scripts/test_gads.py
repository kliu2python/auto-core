import asyncio
import logging
import json
from app.engine.soar.core.mobile.clients import GADSClient

async def main():
    logging.basicConfig(level=logging.INFO)
    client = GADSClient()
    print("Fetching devices from GADS...")
    devices = await client.get_available_devices()
    print(f"Found {len(devices)} devices:")
    for d in devices:
        print(f" - {d.name} ({d.platform} {d.version}) udid={d.udid} status={d.status}")
    await client.close()

if __name__ == "__main__":
    asyncio.run(main())
