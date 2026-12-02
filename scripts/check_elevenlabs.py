"""Check ElevenLabs authentication and plan without generating audio."""
from __future__ import annotations

import os

import httpx

from backend.adapters.elevenlabs import BASE


def main() -> None:
    key = os.getenv("ELEVENLABS_API_KEY")
    if not key:
        raise SystemExit("Set ELEVENLABS_API_KEY in the process environment.")
    response = httpx.get(f"{BASE}/v1/user", headers={"xi-api-key": key}, timeout=20)
    if response.status_code != 200:
        raise SystemExit(f"ElevenLabs account check returned HTTP {response.status_code}.")
    subscription = response.json().get("subscription") or {}
    print(f"ElevenLabs key accepted. Subscription tier: {subscription.get('tier', 'unavailable')}.")


if __name__ == "__main__":
    main()
