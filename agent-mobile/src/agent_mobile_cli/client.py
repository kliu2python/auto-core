from __future__ import annotations
import time
import requests
from .errors import RemoteApiError

class RemoteApiClient:
    def __init__(self, base_url: str, timeout_s: float = 60.0, auth_token: str = ""):
        self.base_url = base_url.rstrip("/")
        self.timeout_s = timeout_s
        self.auth_token = auth_token

    def _headers(self):
        headers = {"Content-Type": "application/json"}
        if self.auth_token:
            headers["Authorization"] = f"Bearer {self.auth_token}"
        return headers

    def _handle(self, response):
        try:
            response.raise_for_status()
        except requests.HTTPError as exc:
            detail = ""
            try:
                payload = response.json()
                detail = payload.get("detail") or payload
            except Exception:
                detail = response.text
            raise RemoteApiError(f"HTTP {response.status_code}: {detail}") from exc
        try:
            return response.json()
        except Exception as exc:
            raise RemoteApiError("Remote API returned non-JSON response") from exc

    def healthz(self):
        r = requests.get(f"{self.base_url}/healthz", timeout=self.timeout_s, headers=self._headers())
        return self._handle(r)

    def list_devices(self):
        r = requests.get(f"{self.base_url}/devices", timeout=self.timeout_s, headers=self._headers())
        return self._handle(r)

    def list_claims(self):
        r = requests.get(f"{self.base_url}/claims", timeout=self.timeout_s, headers=self._headers())
        return self._handle(r)

    def list_workers(self):
        r = requests.get(f"{self.base_url}/workers", timeout=self.timeout_s, headers=self._headers())
        return self._handle(r)

    def claim_device(self, owner_id: str, pool_id: str, provider: str, provider_device_id: str, lease_ttl_s: int = 60, force: bool = False):
        r = requests.post(
            f"{self.base_url}/claims",
            headers=self._headers(),
            json={
                "owner_id": owner_id,
                "pool_id": pool_id,
                "provider": provider,
                "provider_device_id": provider_device_id,
                "lease_ttl_s": lease_ttl_s,
                "force": force,
            },
            timeout=self.timeout_s,
        )
        return self._handle(r)

    def release_device(self, owner_id: str, pool_id: str, provider: str, provider_device_id: str):
        r = requests.request(
            "DELETE",
            f"{self.base_url}/claims",
            headers=self._headers(),
            params={
                "pool_id": pool_id,
                "provider": provider,
                "provider_device_id": provider_device_id,
            },
            json={"owner_id": owner_id},
            timeout=self.timeout_s,
        )
        return self._handle(r)

    def heartbeat_claim(self, device_id: int, owner_id: str, extend_s: int = 60):
        r = requests.post(
            f"{self.base_url}/claims/{device_id}/heartbeat",
            headers=self._headers(),
            params={"owner_id": owner_id, "extend_s": extend_s},
            timeout=self.timeout_s,
        )
        return self._handle(r)

    def submit_task(
        self,
        owner_id: str,
        pool_id: str,
        provider: str,
        provider_device_id: str,
        task_type: str,
        payload: dict,
        priority: int = 100,
        required_worker_labels: list[str] | None = None,
        max_attempts: int = 3,
        retry_backoff_s: int = 5,
    ):
        r = requests.post(
            f"{self.base_url}/tasks",
            headers=self._headers(),
            json={
                "owner_id": owner_id,
                "pool_id": pool_id,
                "provider": provider,
                "provider_device_id": provider_device_id,
                "task_type": task_type,
                "payload": payload,
                "priority": priority,
                "required_worker_labels": required_worker_labels or [],
                "max_attempts": max_attempts,
                "retry_backoff_s": retry_backoff_s,
            },
            timeout=self.timeout_s,
        )
        return self._handle(r)

    def get_task(self, task_id: int):
        r = requests.get(f"{self.base_url}/tasks/{task_id}", timeout=self.timeout_s, headers=self._headers())
        return self._handle(r)

    def wait_for_task(self, task_id: int, timeout_s: float = 60.0, poll_s: float = 0.8):
        deadline = time.time() + timeout_s
        while time.time() < deadline:
            task = self.get_task(task_id)
            if task["status"] == "completed":
                return task
            if task["status"] == "failed":
                raise RemoteApiError(task.get("error_message") or "task failed")
            time.sleep(poll_s)
        raise RemoteApiError(f"task timed out after {timeout_s}s")

    def get_latest_snapshot(self, device_id: int, owner_id: str):
        r = requests.get(
            f"{self.base_url}/devices/{device_id}/snapshot/latest",
            headers=self._headers(),
            params={"owner_id": owner_id},
            timeout=self.timeout_s,
        )
        return self._handle(r)
    
    def download_artifact(self, task_id: int, out_path: str):
        r = requests.get(
            f"{self.base_url}/tasks/{task_id}/artifact",
            stream=True,
            timeout=self.timeout_s,
            headers=self._headers(),
        )
        r.raise_for_status()

        with open(out_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)

        return {"ok": True, "local_path": out_path}
