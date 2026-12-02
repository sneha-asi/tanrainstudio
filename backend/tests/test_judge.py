import httpx
import pytest
from pydantic import SecretStr

from backend import judge
from backend.checks.engine import CheckItem
from backend.executors import Context
from backend.registry import BY_ID
from backend.store import FilmStore


@pytest.mark.asyncio
@pytest.mark.parametrize("method", ["TEXT", "VISION"])
async def test_live_judge_sends_model_and_step_evidence(settings, tmp_path, monkeypatch, method):
    import json
    import openai

    requests = []

    def respond(req):
        payload = json.loads(req.content)
        requests.append(payload)
        return httpx.Response(200, json={
            "id": "resp_judge", "object": "response", "created_at": 1, "model": payload["model"],
            "status": "completed", "output": [{
                "id": "msg_judge", "type": "message", "role": "assistant", "status": "completed",
                "content": [{"type": "output_text", "annotations": [], "text": json.dumps({"verdicts": [
                    {"check_id": "M1", "passed": True, "note": "Evidence matched."}
                ]})}],
            }],
        })

    client = openai.AsyncOpenAI(api_key="mock", http_client=httpx.AsyncClient(transport=httpx.MockTransport(respond)))
    monkeypatch.setattr(openai, "AsyncOpenAI", lambda **kwargs: client)
    config = settings.model_copy(update={"llm_model": "test-vision-model", "openai_api_key": SecretStr("mock")})
    store = FilmStore(tmp_path / "film")
    store.write_text("form.json", "{}")
    board = store.path("boards/test.png")
    board.parent.mkdir()
    board.write_bytes(b"image content")
    ctx = Context(store, {"steps": {"11": {}}}, config, None, lambda *a, **k: {})
    item = CheckItem("M1", "Check the evidence", method, "BLOCK", "Look", "look.md")
    async with client:
        verdict = await judge.judge(BY_ID[11], ctx, item, 1)
    assert verdict[0]["pass"] is True
    assert requests[0]["model"] == "test-vision-model"
    parts = requests[0]["input"][0]["content"]
    assert any(part["type"] == "input_image" for part in parts) == (method == "VISION")
