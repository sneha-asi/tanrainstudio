import asyncio

import pytest
from fastapi.testclient import TestClient

from backend.app import create_app
from backend.config import REPO, Settings

FORM = REPO / "fixtures" / "replay" / "stargazing" / "brand" / "form.json"


@pytest.fixture
def settings(tmp_path):
    return Settings(_env_file=None, films_dir=tmp_path / "films", replay_delay=0)


@pytest.fixture
def client(settings):
    with TestClient(create_app(settings)) as c:
        yield c


@pytest.fixture
def form():
    import json
    f = json.loads(FORM.read_text())
    f.pop("_note", None)
    return f


def wait_for(client, film_id, pred, timeout=30):
    """Polls the film until pred(film) is true."""
    import time
    end = time.time() + timeout
    while time.time() < end:
        film = client.get(f"/api/films/{film_id}").json()
        if pred(film):
            return film
        time.sleep(0.05)
    raise AssertionError(f"timed out; current = {film['current']}")
