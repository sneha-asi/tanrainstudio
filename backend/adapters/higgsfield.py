"""Higgsfield adapter (docs/lld.md §8.3; facts in skills/tool-stack/references/higgsfield-api.md).

estimate (free) -> submit (Idempotency-Key, job written to jobs.jsonl before returning) -> poll ->
download at once -> delete after delivery. The key is read from settings and only ever sent here.
"""
from __future__ import annotations

import asyncio
import math
from pathlib import Path

import httpx

BASE = "https://api.higgsfield.ai"
TERMINAL = {"completed", "failed", "nsfw", "canceled"}


class ProviderError(Exception):
    def __init__(self, status: int, detail: str):
        super().__init__(f"{status}: {detail}")
        self.status, self.detail = status, detail


class Higgsfield:
    def __init__(self, key: str, transport: httpx.AsyncBaseTransport | None = None, poll_s: float = 5.0):
        self.headers = {"Authorization": f"Key {key}"}
        self.transport, self.poll_s = transport, poll_s

    def client(self) -> httpx.AsyncClient:
        return httpx.AsyncClient(base_url=BASE, headers=self.headers, timeout=60, transport=self.transport)

    async def _post(self, path: str, body: dict, headers: dict | None = None) -> dict:
        async with self.client() as c:
            for _ in range(5):
                r = await c.post(path, json=body, headers=headers or {})
                if r.status_code == 429:          # account queue full: not charged, wait as told
                    await asyncio.sleep(float(r.headers.get("Retry-After", "10")))
                    continue
                if r.status_code == 503:
                    await asyncio.sleep(5)
                    continue
                break
        if r.status_code >= 400:
            try:
                detail = r.json().get("detail", r.text)
            except Exception:
                detail = r.text
            raise ProviderError(r.status_code, str(detail))
        return r.json()

    async def estimate(self, model: str, body: dict) -> float:
        d = await self._post(f"/estimate/{model}", body)
        for field in ("usd", "price_usd", "cost"):
            if field not in d or isinstance(d[field], bool):
                continue
            try:
                price = float(d[field])
            except (TypeError, ValueError):
                continue
            if math.isfinite(price) and price >= 0:
                return price
        raise ValueError(f"Higgsfield estimate did not include a recognized USD price. Fields: {sorted(d)}")

    async def submit(self, model: str, body: dict, idempotency_key: str, on_accept=None) -> dict:
        d = await self._post(f"/{model}", body, {"Idempotency-Key": idempotency_key})
        job = {"job_id": d["request_id"], "model": model, "status": d.get("status"), "idempotency_key": idempotency_key}
        if on_accept:
            on_accept(job)                       # saved before anything else can fail
        return job

    async def poll(self, job: dict, timeout_s: float = 900) -> dict:
        async with self.client() as c:
            waited = 0.0
            while waited < timeout_s:
                r = await c.get(f"/requests/{job['job_id']}/status")
                r.raise_for_status()
                d = r.json()
                if d.get("status") in TERMINAL:
                    return d
                await asyncio.sleep(self.poll_s)
                waited += self.poll_s
        raise TimeoutError(f"job {job['job_id']} still running after {timeout_s:.0f}s")

    @staticmethod
    def output_url(status: dict) -> str | None:
        if status.get("video"):
            return status["video"].get("url")
        if status.get("images"):
            return status["images"][0].get("url")
        return None

    async def download(self, url: str, dest: Path) -> Path:
        dest.parent.mkdir(parents=True, exist_ok=True)
        async with httpx.AsyncClient(timeout=300, transport=self.transport) as c:
            r = await c.get(url)
            r.raise_for_status()
            dest.write_bytes(r.content)
        return dest

    async def delete(self, job_id: str) -> None:
        async with self.client() as c:
            response = await c.delete(f"/requests/{job_id}")
            response.raise_for_status()
