"""M3-M7: look, plates and repairs, locked text and cost, generation with repair, finishing."""
import json

import pytest

from backend import assembler, cost, media
from backend.config import REPO
from backend.executors import Context
from backend.repair import choose, classify
from backend.store import FilmStore
from backend.tests.conftest import wait_for

SK = REPO / "skills"


def run_to(c, fid, stop):
    return wait_for(c, fid, lambda f: f["current"] and (f["current"]["stop"] == stop or f["current"]["status"] == "needs_user"), 60)


def through(c, form, until):
    fid = c.post("/api/films", json=form).json()["id"]
    c.post(f"/api/films/{fid}/run")
    plan = [("story", "Brave in the Dark"), ("story", None), ("moodboard", "fix"), ("storyboard", None), ("cost", None)]
    for stop, choice in plan:
        f = run_to(c, fid, stop)
        if (stop, choice) == until:
            return fid, f
        assert c.post(f"/api/films/{fid}/stops/{stop}/approve", json={"choice": choice}).status_code == 200, f["current"]
    return fid, wait_for(c, fid, lambda f: f["current"] is None or f["current"]["status"] == "needs_user", 120)


# M3 --------------------------------------------------------------------------
def test_style_prefix_naming_a_story_object_goes_to_the_brand_with_a_fix(client, form):
    fid, f = through(client, form, ("moodboard", "fix"))
    stop = client.get(f"/api/films/{fid}/stops/moodboard").json()
    assert stop["issue"]["because"] == "M11" and stop["issue"]["rung"] == 7
    assert "fairy lights" in stop["style_prefix"] and "fairy lights" not in stop["suggested_prefix"]
    assert [l["title"] for l in stop["looks"]][:2] == ["Look A — Lantern Night", "Look B — Storybook Soft"]
    client.post(f"/api/films/{fid}/stops/moodboard/approve", json={"choice": "fix"})
    f = run_to(client, fid, "storyboard")
    assert "style-prefix.md" in f["state"]["locks"]
    frames = client.get(f"/api/films/{fid}/stops/storyboard").json()["frames"]
    assert [x["beat"] for x in frames] == ["01-01", "02-01", "03-01", "04-01", "05-01"]
    client.post(f"/api/films/{fid}/stops/storyboard/approve", json={})
    f = run_to(client, fid, "cost")
    assert "grade/targets.json" in f["files"]


def test_keeping_the_leaky_prefix_is_the_brands_call_and_then_blocks_before_spend(client, form):
    fid, _ = through(client, form, ("moodboard", "fix"))
    client.post(f"/api/films/{fid}/stops/moodboard/approve", json={"choice": "as written"})
    f = run_to(client, fid, "storyboard")
    client.post(f"/api/films/{fid}/stops/storyboard/approve", json={})
    f = wait_for(client, fid, lambda f: f["current"]["status"] == "needs_user", 60)
    assert f["current"]["step"] == 23 and "fairy lights" in f["state"]["steps"]["23"]["note"]
    assert f["state"]["cost"]["used"] == 0


# M4 --------------------------------------------------------------------------
def test_plate_fixtures_fail_the_right_checks_and_get_the_library_repair(client, form):
    fid, f = through(client, form, ("cost", None))
    v = client.get(f"/api/films/{fid}/log/verdicts").json()
    fails = {(x["check_id"], x["attempt"]) for x in v if x["pass"] is False and x["stage"] == "plates"}
    assert ("S1", 1) in fails                    # wrong face
    assert ("S21", 2) in fails                   # the "15 cm" stray text
    assert ("SO3", 1) in fails                   # fairy lights in the empty location plates
    reps = {(r["because"], r["repair"]) for r in client.get(f"/api/films/{fid}/log/repairs").json()}
    assert ("S1", "reference swap") in reps      # master plate first
    assert ("S21", "image edit") in reps         # Kling edit "remove all printed text"
    assert all(f["state"]["steps"][s]["status"] == "locked" for s in ("18", "19", "20"))


def test_repair_choice_reads_the_taxonomy():
    assert classify("S21", SK) == "Stray text and artefacts" and choose("Stray text and artefacts", 1, SK, "plate") == 3
    assert choose("Look and colour", 1, SK, "shot") == 2 and choose("Budget", 1, SK) == 7
    assert choose("Identity", 1, SK, "plate") == 4


# M5 --------------------------------------------------------------------------
def test_changing_one_character_of_a_locked_phrase_blocks(tmp_path, settings):
    store = FilmStore(tmp_path / "f")
    fx = REPO / "fixtures/replay/stargazing"
    for rel in ["locked.json", "setups.csv", "shotlist/shots.json"]:
        store.write_bytes(rel, (fx / rel).read_bytes())
    store.write_text("style-prefix.md", "# Style\n\nCinematic realism, natural film look.\n")
    ctx = Context(store=store, state={"options": {}}, settings=settings, fake=None, publish=lambda *a, **k: {})
    shot = store.read_json("shotlist/shots.json")[0]
    prompt = assembler.assemble(shot, ctx)
    lk = assembler.locked(ctx)
    assert lk["wardrobe"]["NOOR"] in prompt and prompt.startswith("Cinematic realism, natural film look.")
    lk["wardrobe"]["NOOR"] = lk["wardrobe"]["NOOR"].replace("navy", "nAvy")
    with pytest.raises(assembler.LockedTextError, match="B8"):
        assembler.verify(prompt, shot, lk)


def test_cost_stop_shows_range_estimate_and_maximum_and_gates_generation(client, form):
    fid, f = through(client, form, ("cost", None))
    stop = client.get(f"/api/films/{fid}/stops/cost").json()
    assert stop["estimate"]["estimate"] == 5.21 and stop["estimate"]["maximum"] == 15.63  # = the recorded run's estimate
    assert stop["cost"]["range"][0] < stop["cost"]["range"][1] and stop["plates_locked"]
    assert f["state"]["steps"]["27"]["status"] == "waiting" and f["state"]["cost"]["used"] == 0
    assert cost.billed_seconds(3.2) == 4 and cost.billed_seconds(20) == 15


# M6 --------------------------------------------------------------------------
def test_replay_generation_fails_repairs_and_passes_a_shot(client, form):
    fid, f = through(client, form, ("never", None))
    assert f["current"]["step"] == 27 and "05-01" in f["state"]["steps"]["27"]["note"]
    shots = f["state"]["steps"]["27"]["shots"]
    assert shots["02-01"]["status"] == "locked" and shots["02-01"]["clip"] == "grade/02-01_matched.mp4"
    v = [x for x in client.get(f"/api/films/{fid}/log/verdicts").json() if x["target"] == "02-01" and x["check_id"] == "G19"]
    assert [x["pass"] for x in v] == [False, True]
    reps = client.get(f"/api/films/{fid}/log/repairs").json()
    assert {"target": "02-01", "repair": "colour match"}.items() <= [r for r in reps if r["target"] == "02-01"][0].items()
    jobs = client.get(f"/api/films/{fid}/log/jobs").json()
    assert len(jobs) == 4 and all(j["idempotency_key"].endswith(":1") for j in jobs)
    assert 0 < f["state"]["cost"]["used"] <= f["state"]["cost"]["approved"] * 1.25


def test_budget_cap_stops_generation_before_spending(client, form):
    form["options"]["budget_cap_usd"] = 1.0
    fid, f = through(client, form, ("never", None))
    shots = f["state"]["steps"]["27"]["shots"]
    assert sum(s["status"] == "locked" for s in shots.values()) <= 1
    assert f["state"]["cost"]["used"] <= 1.0
    assert any("budget" in s.get("reason", "") for s in shots.values())


# M7 --------------------------------------------------------------------------
def test_film_ends_with_every_format_and_final_checks_green(client, form):
    fid, f = through(client, form, ("never", None))
    client.post(f"/api/films/{fid}/shots/05-01/leave-out")
    f = wait_for(client, fid, lambda f: f["current"] is None or f["current"]["status"] == "needs_user", 120)
    assert f["current"] is None
    downloads = client.get(f"/api/films/{fid}/downloads").json()
    assert {d["label"] for d in downloads} == {"16:9", "9:16"}
    root = f["state"]["film"]
    for d in downloads:
        r = client.get(f"/api/films/{fid}/files/{d['path']}")
        assert r.status_code == 200 and len(r.content) > 10000
    v = client.get(f"/api/films/{fid}/log/verdicts").json()
    final = {x["check_id"]: x["pass"] for x in v if x["stage"] == "final-cut" and x["pass"] is not None}
    assert final.get("F1") is True and final.get("F11") is True and final.get("F2") is True
    log = client.get(f"/api/films/{fid}/log/decisions").json()
    assert any("leave out shot 05-01" in d["decision"] for d in log)


# M8 --------------------------------------------------------------------------
def test_character_change_reruns_only_that_characters_shots_with_cost_first(client, form):
    from backend.tests.test_production import through
    fid, f = through(client, form, ("never", None))
    client.post(f"/api/films/{fid}/shots/05-01/leave-out")
    f = wait_for(client, fid, lambda f: f["current"] is None, 120)
    before = f["state"]["steps"]["27"]["shots"]
    new = "a late-20s woman with warm olive skin and a long dark-brown side braid, wearing a red raincoat"
    prev = client.post(f"/api/films/{fid}/changes/preview", json={"kind": "character", "name": "NOOR", "text": new}).json()
    assert prev["shots"] == ["01-01", "03-01", "04-01"] and prev["unchanged_shots"] == ["02-01", "05-01"]
    assert prev["cost"] == round(1.041 + 1.2145 + 1.041, 2)
    assert client.post(f"/api/films/{fid}/changes/preview", json={"kind": "character", "name": "ZED", "text": "x"}).status_code == 422
    client.post(f"/api/films/{fid}/changes/apply", json={"kind": "character", "name": "NOOR", "text": new})
    f = wait_for(client, fid, lambda f: f["current"] is None and f["state"]["steps"]["30"]["status"] == "locked"
                 and f["state"]["steps"]["27"]["shots"]["01-01"]["attempt"] == 2, 120)
    after = f["state"]["steps"]["27"]["shots"]
    assert after["02-01"] == before["02-01"]                     # ASHA-only shot untouched
    assert all(after[b]["attempt"] == 2 for b in ["01-01", "03-01", "04-01"])
    prompts = {p["beat"]: p["prompt"] for p in json.loads(client.get(f"/api/films/{fid}/files/shotlist/prompts.json").content)}
    assert new in prompts["01-01"] and "navy quilted vest" not in prompts["01-01"]
