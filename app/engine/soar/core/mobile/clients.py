import httpx
import logging
import asyncio
import json
from typing import List, Dict, Any, Optional
from pydantic import BaseModel

logger = logging.getLogger("MobileClients")

class DeviceInfo(BaseModel):
    id: str
    name: str
    platform: str # "android" or "ios"
    version: str
    status: str # "available", "busy", "offline"
    udid: Optional[str] = None
    provider: str # "gads" or "emulator_cloud"

class GADSClient:
    """Client for DeviceHub (GADS) API."""
    def __init__(self, base_url: str = "https://devicehub.qa.fortinet-us.com", workspace_id: str = "6941ce4ccc22ee3ac0a3e553"):
        self.base_url = base_url.rstrip("/")
        self.workspace_id = workspace_id
        # Use a longer timeout for SSE or large responses
        self.client = httpx.AsyncClient(verify=False, timeout=30.0)
        self.access_token = None

    async def login(self, username: str = "ljiahao", password: str = "Fortinet01!"):
        """Authenticates and retrieves an access token (Optional for this workspace)."""
        try:
            payload = {"username": username, "password": password}
            response = await self.client.post(f"{self.base_url}/authenticate", json=payload)
            response.raise_for_status()
            data = response.json()
            self.access_token = data.get("access_token")
            if self.access_token:
                self.client.headers.update({"Authorization": f"Bearer {self.access_token}"})
                logger.info(f"GADS login successful for user: {username}")
                return True
            return False
        except Exception as e:
            logger.error(f"GADS login failed: {e}")
            return False

    async def get_available_devices(self) -> List[DeviceInfo]:
        """Fetches available devices from GADS (handles streaming SSE format)."""
        try:
            params = {"workspaceId": self.workspace_id}
            device_list = []
            
            # Use streaming to handle SSE properly
            async with self.client.stream("GET", f"{self.base_url}/available-devices", params=params) as response:
                response.raise_for_status()
                
                # SSE can be tricky with httpx; we'll manually buffer if needed
                buffer = ""
                async for chunk in response.aiter_text():
                    buffer += chunk
                    # Look for complete data lines in the buffer
                    if "\n" in buffer:
                        lines = buffer.split("\n")
                        # Keep the last partial line in the buffer
                        buffer = lines[-1]
                        
                        for line in lines[:-1]:
                            line = line.strip()
                            if line.startswith("data:"):
                                try:
                                    json_str = line[5:].strip()
                                    if json_str.startswith("[") and json_str.endswith("]"):
                                        data = json.loads(json_str)
                                        if isinstance(data, list):
                                            device_list = data
                                            # We got our snapshot, exit the stream
                                            return self._parse_device_list(device_list)
                                except:
                                    continue
                
            return self._parse_device_list(device_list)
        except Exception as e:
            logger.error(f"Failed to fetch GADS devices: {e}")
            return []

    def _parse_device_list(self, device_list: List[Dict]) -> List[DeviceInfo]:
        devices = []
        for item in device_list:
            d = item.get("info", {})
            devices.append(DeviceInfo(
                id=d.get("udid", "unknown"),
                name=d.get("name", d.get("model", "Unknown Device")),
                platform=d.get("os", "unknown").lower(),
                version=d.get("os_version", d.get("version", "unknown")),
                status="available" if not item.get("in_use") else "busy",
                udid=d.get("udid"),
                provider="gads"
            ))
        return devices

    async def close(self):
        await self.client.aclose()

class EmulatorCloudClient:
    """Client for Emulator Cloud Hub API."""
    def __init__(self, base_url: str = "http://10.160.24.88:32677"):
        self.base_url = base_url.rstrip("/")
        self.client = httpx.AsyncClient(timeout=20.0)

    async def get_status(self) -> bool:
        """Checks if the service is ready."""
        try:
            response = await self.client.get(f"{self.base_url}/dhub/ready")
            return response.status_code == 200
        except:
            return False

    async def get_active_emulators(self, user: str = "all") -> List[DeviceInfo]:
        """Lists currently running emulators."""
        try:
            response = await self.client.get(f"{self.base_url}/dhub/emulator/list/{user}")
            response.raise_for_status()
            data = response.json()
            
            # API returns {"results": []}
            device_list = data.get("results", []) if isinstance(data, dict) else data
            
            devices = []
            for d in device_list:
                devices.append(DeviceInfo(
                    id=d.get("pod_name", "unknown"),
                    name=f"Cloud-Android-{d.get('version', '??')}",
                    platform="android",
                    version=d.get("version", "unknown"),
                    status="available" if d.get("status") == "Running" else "busy",
                    udid=d.get("adb_serial"),
                    provider="emulator_cloud"
                ))
            return devices
        except Exception as e:
            logger.error(f"Failed to fetch active emulators: {e}")
            return []

    async def create_emulator(self, version: str = "14", creator: str = "automation") -> Optional[str]:
        """Triggers emulator creation and returns pod_name."""
        try:
            payload = {"os": "android", "version": version, "creator": creator}
            logger.info(f"Requesting emulator creation: {payload}")
            response = await self.client.post(f"{self.base_url}/dhub/emulator/create", json=payload)
            response.raise_for_status()
            data = response.json()
            return data.get("pod_name")
        except Exception as e:
            logger.error(f"Failed to create emulator: {e}")
            return None

    async def check_emulator(self, pod_name: str) -> Optional[int]:
        """Checks pod status and returns adb_port if Running."""
        try:
            response = await self.client.get(f"{self.base_url}/dhub/emulator/check/{pod_name}")
            response.raise_for_status()
            data = response.json()
            results = data.get("results", {})
            if results.get("status") == "Running":
                return results.get("adb_port")
            return None
        except Exception as e:
            logger.error(f"Error checking emulator {pod_name}: {e}")
            return None

    async def check_device_status(self, pod_name: str) -> bool:
        """Checks if the android device inside the pod is ready."""
        try:
            response = await self.client.get(f"{self.base_url}/dhub/emulator/device/check/{pod_name}")
            response.raise_for_status()
            data = response.json()
            results = data.get("results", {})
            if not isinstance(results, str) and results.get("status") == "ready":
                return True
            return False
        except Exception as e:
            logger.error(f"Error checking device status for {pod_name}: {e}")
            return False

    async def provision_and_wait(self, version: str = "14", timeout: int = 180) -> Optional[Dict[str, Any]]:
        """Full lifecycle: Create -> Wait for Pod -> Wait for Device."""
        pod_name = await self.create_emulator(version)
        if not pod_name:
            return None
        
        logger.info(f"Emulator pod created: {pod_name}. Waiting for readiness...")
        
        start_time = asyncio.get_event_loop().time()
        adb_port = None
        
        # Phase 1: Wait for Pod 'Running'
        while asyncio.get_event_loop().time() - start_time < timeout:
            adb_port = await self.check_emulator(pod_name)
            if adb_port:
                logger.info(f"Pod {pod_name} is Running. ADB Port: {adb_port}")
                break
            await asyncio.sleep(5)
        
        if not adb_port:
            logger.error(f"Timeout waiting for pod {pod_name} to be Running")
            await self.delete_emulator(pod_name)
            return None
            
        # Phase 2: Wait for Device 'ready'
        while asyncio.get_event_loop().time() - start_time < timeout:
            if await self.check_device_status(pod_name):
                logger.info(f"Device in pod {pod_name} is ready.")
                return {"pod_name": pod_name, "adb_port": adb_port}
            await asyncio.sleep(5)
            
        logger.error(f"Timeout waiting for device in pod {pod_name} to be ready")
        await self.delete_emulator(pod_name)
        return None

    async def delete_emulator(self, pod_name: str, creator: str = "automation") -> bool:
        """Deletes/Terminates an emulator."""
        try:
            payload = {"pod_name": pod_name, "creator": creator}
            logger.info(f"Deleting emulator: {payload}")
            response = await self.client.post(f"{self.base_url}/dhub/emulator/delete", json=payload)
            return response.status_code == 200
        except Exception as e:
            logger.error(f"Failed to delete emulator {pod_name}: {e}")
            return False

    async def close(self):
        await self.client.aclose()
