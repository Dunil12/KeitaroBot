import logging
import os
from datetime import datetime

import httpx

logger = logging.getLogger(__name__)

LOG_FILE = "logs/history.log"


def _write_log(username: str, method: str, endpoint: str, status: int) -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = (
        f"[{timestamp}] USER: {username} | METHOD: {method} "
        f"| ENDPOINT: {endpoint} | STATUS: {status}\n"
    )
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line)


class KeitaroClient:
    def __init__(self) -> None:
        base_url = os.getenv("KEITARO_URL", "").rstrip("/")
        api_key = os.getenv("KEITARO_API_KEY", "")
        self._base = f"{base_url}/admin_api/v1"
        self._headers = {"Api-Key": api_key, "Content-Type": "application/json"}

    async def get(self, endpoint: str, params: dict | None = None, username: str = "unknown") -> dict:
        url = f"{self._base}{endpoint}"
        async with httpx.AsyncClient() as client:
            response = await client.get(url, headers=self._headers, params=params)
        _write_log(username, "GET", endpoint, response.status_code)
        response.raise_for_status()
        return response.json()

    async def post(self, endpoint: str, payload: dict, username: str = "unknown") -> dict:
        url = f"{self._base}{endpoint}"
        async with httpx.AsyncClient() as client:
            response = await client.post(url, headers=self._headers, json=payload)
        _write_log(username, "POST", endpoint, response.status_code)
        response.raise_for_status()
        return response.json()

    async def put(self, endpoint: str, payload: dict, username: str = "unknown") -> dict:
        url = f"{self._base}{endpoint}"
        async with httpx.AsyncClient() as client:
            response = await client.put(url, headers=self._headers, json=payload)
        _write_log(username, "PUT", endpoint, response.status_code)
        response.raise_for_status()
        return response.json()
