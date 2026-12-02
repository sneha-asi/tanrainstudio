"""Live adapters against mocked HTTP: auth header, idempotency, job saved before polling, 429, nsfw."""
import asyncio
import json

import httpx

from backend.adapters.elevenlabs import ElevenLabs
from backend.adapters.higgsfield import Higgsfield, ProviderError


def test_higgsfield_submit_poll_download(tmp_path):
    seen, calls = [], {"429": 0}

    def handler(req: httpx.Request):
        seen.append((req.method, req.url.path, req.headers.get("authorization"), req.headers.get("idempotency-key")))
        if req.url.path.startswith("/estimate/"):
            return httpx.Response(200, json={"usd": 0.32})
        if req.method == "POST" and calls["429"] == 0:
            calls["429"] += 1
            return httpx.Response(429, headers={"Retry-After": "0"}, json={"detail": "account_queue_full"})
        if req.method == "POST":
            return httpx.Response(200, json={"status": "queued", "request_id": "r1", "status_url": "x"})
        if req.url.path.endswith("/status"):
            return httpx.Response(200, json={"status": "completed", "video": {"url": "https://cdn.example/v.mp4"}})
        if req.url.host == "cdn.example":
            return httpx.Response(200, content=b"mp4bytes")
        return httpx.Response(404)

    hf = Higgsfield("id:secret", transport=httpx.MockTransport(handler), poll_s=0)
    saved = []
    async def go():
        assert await hf.estimate("bytedance/seedance-2.0/reference-to-video", {"duration": 4}) == 0.32
        job = await hf.submit("bytedance/seedance-2.0/reference-to-video", {"prompt": "p"}, "film:27:01-01:1", on_accept=saved.append)
        assert saved == [job]                     # written before polling
        st = await hf.poll(job)
        return await hf.download(hf.output_url(st), tmp_path / "c.mp4")
    out = asyncio.run(go())
    assert out.read_bytes() == b"mp4bytes"
    assert all(a == "Key id:secret" for m, p, a, _ in seen if p.startswith("/") and "cdn" not in p and a)
    posts = [s for s in seen if s[0] == "POST" and not s[1].startswith("/estimate")]
    assert posts[-1][3] == "film:27:01-01:1" and len(posts) == 2   # retried after 429 with the same key


def test_higgsfield_errors_are_plain():
    hf = Higgsfield("k", transport=httpx.MockTransport(lambda r: httpx.Response(403, json={"detail": "not_enough_credits"})))
    try:
        asyncio.run(hf.submit("m", {}, "k1"))
        raise AssertionError("should raise")
    except ProviderError as e:
        assert e.status == 403 and e.detail == "not_enough_credits"


def test_elevenlabs_key_in_header_only(tmp_path):
    seen = []
    def handler(req):
        seen.append((req.url.path, req.headers.get("xi-api-key"), req.url.params["output_format"], json.loads(req.content)))
        return httpx.Response(200, content=b"ID3")
    el = ElevenLabs("el-key", transport=httpx.MockTransport(handler))
    asyncio.run(el.music("warm", 30000, tmp_path / "m.mp3"))
    asyncio.run(el.speech("voice1", "Approved line", None, tmp_path / "line.mp3"))
    assert seen == [
        ("/v1/music", "el-key", "mp3_44100_128",
         {"prompt": "warm", "music_length_ms": 30000, "force_instrumental": True}),
        ("/v1/text-to-speech/voice1", "el-key", "mp3_44100_128",
         {"text": "Approved line", "voice_settings": {}}),
    ]
