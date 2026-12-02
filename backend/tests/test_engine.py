"""M1: store, registry, orchestrator gates/locks/resume, events."""
import asyncio
import json

from backend.config import Settings
from backend.orchestrator import Orchestrator
from backend.registry import BY_ID, STEPS, downstream
from backend.store import FilmStore
from backend.tests.conftest import wait_for


def test_registry_has_steps_1_to_30_in_order_with_four_stops():
    assert [s.id for s in STEPS] == list(range(1, 31))
    assert {s.approval for s in STEPS if s.approval} == {"story", "moodboard", "storyboard", "cost"}
    for s in STEPS:
        assert all(a < s.id for a in s.after), f"step {s.id} depends on a later step"


def test_downstream_of_wardrobe_reaches_shots_not_story():
    d = downstream({15})
    assert 27 in d and 30 in d and 6 not in d


def test_store_atomic_write_lock_and_escape(tmp_path):
    s = FilmStore(tmp_path / "f")
    s.write_text("a.md", "hello")
    state = {}
    s.lock(state, ["a.md"])
    assert s.changed_locks(state) == []
    s.write_text("a.md", "hellO")
    assert s.changed_locks(state) == ["a.md"]
    import pytest
    with pytest.raises(ValueError):
        s.path("../outside")


def test_replay_run_moves_steps_to_the_first_stop(client, form):
    fid = client.post("/api/films", json=form).json()["id"]
    assert client.post(f"/api/films/{fid}/run").json()["started"]
    film = wait_for(client, fid, lambda f: f["current"]["status"] == "needs_approval")
    assert film["current"] == {"step": 3, "status": "needs_approval", "stop": "story"}
    steps = film["state"]["steps"]
    assert steps["1"]["status"] == "locked" and steps["2"]["status"] == "skipped"
    assert "brief.md" in film["state"]["locks"]
    assert "concepts.md" in film["files"]
    # later steps are gated
    assert steps["4"]["status"] == "waiting"


def test_full_replay_run_reaches_every_step_and_survives_restart(settings, form):
    from fastapi.testclient import TestClient
    from backend.app import create_app
    with TestClient(create_app(settings)) as c:
        fid = c.post("/api/films", json=form).json()["id"]
        c.post(f"/api/films/{fid}/run")
        wait_for(c, fid, lambda f: f["current"] and f["current"]["status"] == "needs_approval")
        c.post(f"/api/films/{fid}/stops/story/approve", json={"choice": "Brave in the Dark"})
        wait_for(c, fid, lambda f: f["current"]["step"] == 9 and f["current"]["status"] == "needs_approval")
    # simulate a crash mid-step, then a restart
    store = FilmStore(settings.films_dir / fid)
    st = store.state(); st["steps"]["10"]["status"] = "running"; store.save_state(st)
    with TestClient(create_app(settings)) as c:
        assert c.get(f"/api/films/{fid}").json()["state"]["steps"]["10"]["status"] == "waiting"
        c.post(f"/api/films/{fid}/stops/story/approve", json={})
        for stop, choice in [("moodboard", "fix"), ("storyboard", None), ("cost", None)]:
            wait_for(c, fid, lambda f, stop=stop: f["current"] and (f["current"]["stop"] == stop or f["current"]["status"] == "needs_user"))
            assert c.post(f"/api/films/{fid}/stops/{stop}/approve", json={"choice": choice}).status_code == 200
        film = wait_for(c, fid, lambda f: f["current"] is None or f["current"]["status"] in {"needs_user", "failed"}, 60)
        assert film["current"]["step"] == 27 and "05-01" in film["state"]["steps"]["27"]["note"]
        assert c.post(f"/api/films/{fid}/shots/05-01/leave-out").status_code == 200
        film = wait_for(c, fid, lambda f: f["current"] is None or f["current"]["status"] in {"needs_user", "failed"}, 120)
        assert film["current"] is None, film["state"]["steps"]
        assert {"final/film_16x9.mp4", "final/film_9x16.mp4", "final/thumbnail.jpg"} <= set(film["files"])
        log = c.get(f"/api/films/{fid}/log/decisions").json()
        assert [d["author"] for d in log] == ["person"] * len(log) and len(log) >= 5


def test_changed_locked_file_blocks_the_next_step(client, form, settings):
    fid = client.post("/api/films", json=form).json()["id"]
    client.post(f"/api/films/{fid}/run")
    wait_for(client, fid, lambda f: f["current"]["status"] == "needs_approval")
    (settings.films_dir / fid / "brief.md").write_text("tampered")
    client.post(f"/api/films/{fid}/stops/story/approve", json={"choice": "Brave in the Dark"})
    film = wait_for(client, fid, lambda f: f["current"]["status"] == "needs_user")
    assert "brief.md" in film["state"]["steps"][str(film["current"]["step"])]["note"]


def test_approving_a_stop_that_is_not_waiting_is_refused(client, form):
    fid = client.post("/api/films", json=form).json()["id"]
    assert client.post(f"/api/films/{fid}/stops/cost/approve", json={}).status_code == 409


def test_events_are_logged(client, form):
    fid = client.post("/api/films", json=form).json()["id"]
    client.post(f"/api/films/{fid}/run")
    wait_for(client, fid, lambda f: f["current"]["status"] == "needs_approval")
    ev = client.get(f"/api/films/{fid}/log/events").json()
    assert any(e["type"] == "step" and e["status"] == "locked" for e in ev)
    assert any(e["type"] == "stop" and e["stop"] == "story" for e in ev)
