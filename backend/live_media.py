"""Live image, video and music steps: Higgsfield and ElevenLabs. Same checks as replay.

Untested against the real services in this build (no keys in the build session); covered by
unit tests with mocked HTTP. The first real test is one 4 s 480p shot (docs/build-plan.md).
"""
from __future__ import annotations

from pydantic import BaseModel

from backend import cost
from backend.adapters.elevenlabs import ElevenLabs
from backend.adapters.higgsfield import Higgsfield, ProviderError
from backend.executors import Context, NeedsUser
from backend.registry import Step
from backend.store import now

IMAGE_MODEL = {11: "higgsfield-ai/soul/cinema", 13: "higgsfield-ai/soul/cinema", 18: "higgsfield-ai/soul/v2/standard",
               19: "higgsfield-ai/soul/cinema", 20: "kling-image/v4.0/edit"}
VIDEO_MODEL = "bytedance/seedance-2.0/reference-to-video"


def hf(ctx: Context) -> Higgsfield:
    if not ctx.settings.higgsfield_api_key:
        raise NeedsUser("images and video need HIGGSFIELD_API_KEY (add it in the environment's secret settings)")
    return Higgsfield(ctx.settings.higgsfield_api_key.get_secret_value())


class ImagePlan(BaseModel):
    class I(BaseModel):
        path: str
        prompt: str
        ref: str | None = None
    images: list[I]


async def images(step: Step, ctx: Context) -> str | None:
    from backend.live import inputs_text
    from backend.llm import provider
    from backend.skills import system_prompt
    plan = await provider(ctx.settings).parse(system_prompt(step, ctx.settings.skills_dir), inputs_text(step, ctx) + [
        {"type": "text", "text": f"Write one image prompt per file for step {step.id} ({step.name}); paths under {step.outputs}. "
                                 "No measurements or numbers in prompts."}], ImagePlan)
    urls = ctx.store.read_json("plates/urls.json", {})
    client = hf(ctx)
    ratio = ctx.options.get("aspect_ratios", ["16:9"])[0]
    for i, im in enumerate(plan.images):
        body = {"prompt": im.prompt, "aspect_ratio": ratio}
        if step.id == 20 and im.ref and im.ref in urls:
            body["image_urls"] = [urls[im.ref]]
        job = await client.submit(IMAGE_MODEL[step.id], body, f"{ctx.store.id}:{step.id}:{i}:1",
                                  on_accept=lambda j: ctx.store.append_jsonl("jobs.jsonl", {**j, "time": now()}))
        status = await client.poll(job)
        url = client.output_url(status)
        if status["status"] != "completed" or not url:
            raise NeedsUser(f"{im.path}: provider returned {status['status']}")
        await client.download(url, ctx.store.path(im.path))
        urls[im.path] = url
    ctx.store.write_json("plates/urls.json", urls)
    return f"{len(plan.images)} images"


async def produce_shot(ctx: Context, p: dict, attempt: int) -> tuple[str, str]:
    """('clip', path) or ('blocked', reason)."""
    client = hf(ctx)
    urls = ctx.store.read_json("plates/urls.json", {})
    refs = [u for k, u in urls.items() if any(r.split("_")[0].lower() in k.lower() for r in p.get("refs", []))][:9]
    body = {"prompt": p["prompt"], "duration": cost.billed_seconds(p["dur"]), "image_urls": refs,
            "resolution": cost.QUALITY[ctx.options.get("quality", "standard")],
            "aspect_ratio": ctx.options.get("aspect_ratios", ["16:9"])[0], "generate_audio": False}
    try:
        job = await client.submit(VIDEO_MODEL, body, f"{ctx.store.id}:27:{p['beat']}:{attempt}",
                                  on_accept=lambda j: ctx.store.append_jsonl("jobs.jsonl", {**j, "beat": p["beat"], "attempt": attempt, "time": now()}))
    except ProviderError as e:
        return "blocked", f"provider said {e.detail} (not charged)"
    status = await client.poll(job)
    if status["status"] != "completed":
        return "blocked", f"provider returned {status['status']} (not charged)"
    dest = ctx.store.path(f"clips/{p['beat']}_a{attempt}.mp4")
    await client.download(client.output_url(status), dest)
    return "clip", str(dest)


async def music(step: Step, ctx: Context) -> str | None:
    if not ctx.settings.elevenlabs_api_key:
        raise NeedsUser("music needs ELEVENLABS_API_KEY, or leave music off")
    from backend.checks.code_checks import cue_sheet
    rows = cue_sheet(ctx)
    total_ms = int(float(rows[-1]["end_s"]) * 1000) if rows else 30000
    mood = ctx.options.get("music_mood") or ctx.options.get("tone") or "warm"
    el = ElevenLabs(ctx.settings.elevenlabs_api_key.get_secret_value())
    await el.music(f"{mood}; instrumental; cues: " + "; ".join(f"{r['start_s']}s {r['notes']}" for r in rows), total_ms,
                   ctx.store.path("audio/final/mix.wav"))
    ctx.store.append_jsonl("asset-log.jsonl", {"asset": "audio/final/mix.wav", "source": "ElevenLabs Music",
                                                "licence": "per ElevenLabs plan terms: confirm a paid plan before release"})
    return "music made"
