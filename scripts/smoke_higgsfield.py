"""Run with python -m scripts.smoke_higgsfield. Paid submission requires interactive approval."""
from __future__ import annotations

import argparse
import asyncio
import os
from pathlib import Path
from urllib.parse import urlparse
from uuid import uuid4

from backend.adapters.higgsfield import Higgsfield
from backend.live_media import VIDEO_MODEL
from backend.media import has_ffmpeg, probe


async def smoke(prompt: str, reference: str, submit: bool) -> None:
    key = os.environ.get("HIGGSFIELD_API_KEY")
    if not key:
        raise SystemExit("Set HIGGSFIELD_API_KEY in the process environment.")
    if submit and not has_ffmpeg():
        raise SystemExit("ffmpeg and ffprobe must be on PATH before submission.")
    client = Higgsfield(key)
    body = {"prompt": prompt, "image_urls": [reference], "duration": 4, "resolution": "480p",
            "aspect_ratio": "16:9", "generate_audio": False}
    price = await client.estimate(VIDEO_MODEL, body)
    print(f"Estimated cost for one shot: USD {price:.4f}")
    if not submit or input("Approve this single paid shot? Type yes: ").strip().lower() != "yes":
        return
    run_id = uuid4().hex
    job = await client.submit(VIDEO_MODEL, body, f"tanrain-smoke:{run_id}", on_accept=save_job)
    status = await client.poll(job)
    url = client.output_url(status)
    if status.get("status") != "completed" or not url:
        raise SystemExit(f"Job ended with status {status.get('status')}. See films/smoke/jobs.jsonl.")
    dest = Path("films/smoke") / f"{run_id}.mp4"
    await client.download(url, dest)
    print(f"{dest} {probe(dest)}")
    await client.delete(job["job_id"])


def save_job(job: dict) -> None:
    import json

    dest = Path("films/smoke/jobs.jsonl")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open("a") as log:
        log.write(json.dumps(job) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prompt", required=True, help="Your approved smoke shot prompt")
    parser.add_argument("--reference", required=True, help="One public HTTPS reference image")
    parser.add_argument("--submit", action="store_true", help="Ask for approval after the free estimate")
    args = parser.parse_args()
    url = urlparse(args.reference)
    if url.scheme != "https" or not url.hostname or url.username or url.password:
        parser.error("Reference must be a public HTTPS image URL.")
    asyncio.run(smoke(args.prompt, args.reference, args.submit))


if __name__ == "__main__":
    main()
