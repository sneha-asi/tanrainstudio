import pytest
from fastapi.testclient import TestClient

from backend.app import app
from backend.config import Settings, get_settings

client = TestClient(app)


def test_health_defaults_to_replay():
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"
    assert r.json()["run_mode"] == "replay"


def test_secrets_never_reach_the_browser():
    secret = "sk-test-SHOULD-NOT-LEAK"
    app.dependency_overrides[get_settings] = lambda: Settings(openai_api_key=secret, higgsfield_api_key="id:" + secret)
    try:
        body = client.get("/api/health").text
        assert secret not in body
        assert client.get("/api/health").json()["configured"] == {"llm": True, "higgsfield": True, "elevenlabs": False, "firecrawl": False}
    finally:
        app.dependency_overrides.clear()


def test_replay_fixture_loads():
    assert "stargazing" in client.get("/api/replay/films").json()
    film = client.get("/api/replay/films/stargazing").json()
    assert film["state"]["film"] == "stargazing-friends"
    assert "script.md" in film["files"]
    assert any(f.startswith("clips/") and f.endswith(".mp4") for f in film["files"])


def test_replay_rejects_path_escape():
    assert client.get("/api/replay/films/..").status_code == 404
    assert client.get("/api/replay/films/nope").status_code == 404


@pytest.mark.asyncio
async def test_firecrawl_brand_reader_uses_server_key_and_existing_parser():
    import json

    import httpx

    from backend.web import read_site

    def response(request):
        assert request.url == "https://api.firecrawl.dev/v2/scrape"
        assert request.headers["authorization"] == "Bearer mock-key"
        assert json.loads(request.content)["url"] == "https://brand.example"
        return httpx.Response(200, json={"success": True, "data": {
            "rawHtml": "<title>Demo Brand</title><style>body { color: #123456; }</style>"
        }})

    kit = await read_site("https://brand.example", httpx.MockTransport(response), firecrawl_key="mock-key")
    assert kit["name"] == "Demo Brand"
    assert kit["colours"] == ["#123456"]
