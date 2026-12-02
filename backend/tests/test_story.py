"""M2: brand form, website reader, LLM mode guard, skills loader, steps 1-6, the story stop."""
import asyncio

import httpx
import pytest
from pydantic import ValidationError

from backend.config import REPO
from backend.form import BrandForm, defaults_used
from backend.llm import AssistedOptions, SocraticQuestions, mode_schema, parse_for_mode
from backend.registry import BY_ID
from backend.skills import system_prompt
from backend.tests.conftest import wait_for
from backend.web import read_site


def test_form_needs_only_idea_and_brand_and_fills_defaults():
    f = BrandForm.model_validate({"idea": "A Diwali film for our candles", "brand": {"website": "https://brand.example"}})
    assert f.options.length_s == 30 and f.options.aspect_ratios == ["9:16"] and f.options.retries_per_shot == 3
    assert f.options.tone is None  # from the brand kit later, never invented here
    assert "tone" in defaults_used({"length_s": 30})
    with pytest.raises(ValidationError):
        BrandForm.model_validate({"idea": "x film", "brand": {}})
    with pytest.raises(ValidationError):
        BrandForm.model_validate({"idea": "a film", "brand": {"kit": "k"}, "options": {"length_s": 90}})


def test_api_rejects_a_form_without_brand(client):
    assert client.post("/api/films", json={"idea": "a film"}).status_code == 422


def test_website_reader_reads_only_what_is_there():
    html = """<html><head><title>Lumen &amp; Co</title><meta name="description" content="Warm lights for small moments">
    <style>body{font-family:'Fraunces',serif;color:#2b1d0e} .a{background:#F2B544}</style></head>
    <body><img src="/img/logo.svg" alt="logo"><p>Light up the little moments.</p></body></html>"""
    t = httpx.MockTransport(lambda req: httpx.Response(200, text=html))
    kit = asyncio.run(read_site("https://lumen.example/", transport=t))
    assert kit["name"] == "Lumen & Co" and kit["description"].startswith("Warm lights")
    assert kit["colours"] == ["#2b1d0e", "#f2b544"] and kit["fonts"] == ["Fraunces"]
    assert kit["logo"] == "https://lumen.example/img/logo.svg" and kit["missing"] == []


def test_skills_loader_uses_the_repo_skill_files():
    sp = system_prompt(BY_ID[5], REPO / "skills")
    assert sp.startswith('<skill name="screenwriter">') and '<skill name="hook-writer">' in sp
    assert (REPO / "skills" / "screenwriter" / "SKILL.md").read_text()[:200] in sp


class StubLLM:
    def __init__(self, answer):
        self.answer = answer

    async def parse(self, system, content, schema, effort="medium"):
        return schema.model_validate(self.answer)


def test_socratic_mode_returns_only_questions():
    assert set(SocraticQuestions.model_fields) == {"questions"}
    q = asyncio.run(parse_for_mode(StubLLM({"questions": ["Who is it for?"]}), "", [], "socratic"))
    assert q.questions == ["Who is it for?"]
    # a model that tries to hand back a creative answer in Socratic mode is refused by the schema
    with pytest.raises(ValidationError):
        asyncio.run(parse_for_mode(StubLLM({"questions": ["?"], "options": [{"title": "x"}]}), "", [], "socratic"))
    assert mode_schema("assisted") is AssistedOptions


def test_story_stop_offers_three_concepts_then_the_script(client, form):
    fid = client.post("/api/films", json=form).json()["id"]
    client.post(f"/api/films/{fid}/run")
    wait_for(client, fid, lambda f: f["current"]["status"] == "needs_approval")
    stop = client.get(f"/api/films/{fid}/stops/story").json()
    assert stop["phase"] == "concept"
    assert [o["title"] for o in stop["options"]] == ["Clouded Over", "The Last Clear Night", "Brave in the Dark"]
    # the pick must be one of the offered concepts
    assert client.post(f"/api/films/{fid}/stops/story/approve", json={"choice": "Something else"}).status_code == 409
    assert client.post(f"/api/films/{fid}/stops/story/approve", json={"choice": "Brave in the Dark"}).status_code == 200
    film = wait_for(client, fid, lambda f: f["current"]["step"] == 9 and f["current"]["status"] == "needs_approval")
    assert {"synopsis.md", "beat-outline.md", "script.md", "line-timing.md", "cue-sheet.csv"} <= set(film["files"])
    stop = client.get(f"/api/films/{fid}/stops/story").json()
    assert stop["phase"] == "script" and stop["picked"] == "Brave in the Dark" and len(stop["scenes"]) == 5
    log = client.get(f"/api/films/{fid}/log/decisions").json()
    pick = [d for d in log if d.get("decision") == "concept"][0]
    assert pick["author"] == "person" and pick["chosen"] == "Brave in the Dark" and len(pick["options_offered"]) == 3


def test_socratic_film_gets_questions_not_concepts(client, form):
    form["options"]["mode"] = "socratic"
    fid = client.post("/api/films", json=form).json()["id"]
    client.post(f"/api/films/{fid}/run")
    wait_for(client, fid, lambda f: f["current"]["status"] == "needs_approval")
    stop = client.get(f"/api/films/{fid}/stops/story").json()
    assert stop["options"] == [] and len(stop["questions"]) >= 1
    assert client.post(f"/api/films/{fid}/stops/story/approve", json={}).status_code == 409


def test_asking_for_changes_reruns_the_stage_with_the_comment(client, form):
    fid = client.post("/api/films", json=form).json()["id"]
    client.post(f"/api/films/{fid}/run")
    wait_for(client, fid, lambda f: f["current"]["status"] == "needs_approval")
    assert client.post(f"/api/films/{fid}/stops/story/changes", json={"comment": "funnier please"}).status_code == 200
    film = wait_for(client, fid, lambda f: f["current"]["status"] == "needs_approval" and f["state"]["steps"]["3"].get("change_rounds") == 1)
    assert film["state"]["steps"]["3"]["attempt"] == 2


def test_brand_reader_is_live_only(client):
    assert client.post("/api/brand/read", json={"url": "https://x.example"}).status_code == 409
