"""The pipeline as data (docs/lld.md §5, docs/pipeline.md). The orchestrator knows nothing step-specific.

v1 runs steps 1-30; 31-32 (deck, posts) are off. `after` lists the steps whose outputs this step
reads; a step can't start until every one of them is locked or skipped (the gate).
`replay` maps an output path in the film folder to its file in the recorded run.
"""
from __future__ import annotations

from typing import Literal

from pydantic import BaseModel

Kind = Literal["llm", "image", "video", "voice", "music", "web", "media"]
Stop = Literal["story", "moodboard", "storyboard", "cost"]


class Step(BaseModel):
    id: int
    name: str
    plain: str                      # what the brand sees while it runs
    stage: str
    skill: str | None = None
    references: list[str] = []
    kind: Kind
    mode: Literal["assisted", "socratic", "automated"] = "automated"
    after: list[int] = []
    outputs: list[str] = []
    check: str | None = None        # file in skills/director-eye/checks/
    approval: Stop | None = None
    optional_if: str | None = None  # option in the brand form that switches this step on
    skip_if: str | None = None      # expression on options that switches it off
    parallel: bool = False
    replay: dict[str, str] = {}


def S(**kw) -> Step:
    return Step(**kw)


STEPS: list[Step] = [
    S(id=1, name="Brief intake", plain="Reading your idea and brand kit", stage="brief", skill="brief-intake", kind="llm",
      outputs=["brief.md", "brand/"], check="brief.md",
      replay={"brief.md": "brand/brief.md", "brand/README.md": "brand/README.md"}),
    S(id=2, name="Research", plain="Looking at what works in your category", stage="brief", skill="trend-research", kind="web",
      after=[1], outputs=["research/"], check="brief.md", skip_if="replay"),
    S(id=3, name="Concept options", plain="Writing story ideas for you to choose from", stage="brief", skill="brief-intake",
      mode="assisted", kind="llm", after=[1, 2], outputs=["concepts.md", "premise.md"], check="brief.md", approval="story",
      replay={"concepts.md": "concepts.md", "premise.md": "premise.md"}),
    S(id=4, name="Synopsis", plain="Shaping the story", stage="story", skill="screenwriter", kind="llm", after=[3],
      outputs=["synopsis.md", "setups.csv"], check="story.md",
      replay={"synopsis.md": "synopsis.md", "setups.csv": "setups.csv"}),
    S(id=5, name="Beats, scenes and hook", plain="Writing the scenes and the opening hook", stage="story",
      skill="screenwriter", references=["hook-writer"], kind="llm", after=[4], outputs=["beat-outline.md"], check="story.md",
      replay={"beat-outline.md": "beat-outline.md"}),
    S(id=6, name="Timing and lock", plain="Timing the script to your length", stage="story", skill="screenwriter",
      kind="llm", after=[5], outputs=["script.md", "line-timing.md"], check="story.md",
      replay={"script.md": "script.md", "line-timing.md": "line-timing.md"}),
    S(id=7, name="Scratch voices", plain="Recording guide voices", stage="timing", skill="sound-designer", kind="voice",
      after=[6], outputs=["audio/scratch/"], skip_if="voice == 'wordless'"),
    S(id=8, name="Temp sound", plain="Laying in temporary sound", stage="timing", skill="sound-designer", kind="music",
      after=[6], outputs=["audio/temp/"], skip_if="replay"),
    S(id=9, name="Voice-only cut", plain="Setting the timing of every shot", stage="timing", skill="sound-designer",
      kind="media", after=[6, 7, 8], outputs=["cue-sheet.csv", "radio-cut.wav"], check="radio-cut.md", approval="story",
      replay={"cue-sheet.csv": "cue-sheet.csv"}),
    S(id=10, name="Creative parents", plain="Choosing the film's influences", stage="look", skill="moodboarding", kind="llm",
      after=[9], outputs=["handoff.md"], check="look.md", replay={"handoff.md": "boards/look-options.md"}),
    S(id=11, name="Boards", plain="Building the moodboard", stage="look", skill="moodboarding", kind="image", after=[10],
      outputs=["boards/"], check="look.md",
      replay={"boards/look-options.md": "boards/look-options.md", "boards/world.jpg": "boards/plates_world_r3.jpg",
              "boards/characters.jpg": "boards/plates_characters_r2.jpg"}),
    S(id=12, name="Style prefix", plain="Fixing the look in words", stage="look", skill="moodboarding", kind="llm",
      after=[11], outputs=["style-prefix.md"], check="look.md", approval="moodboard",
      replay={"style-prefix.md": "boards/style-prefix.md"}),
    S(id=13, name="Storyboard", plain="Drawing one frame per shot", stage="look", skill="shotlist-builder",
      references=["lira-image-prompts"], kind="image", after=[9, 12], outputs=["storyboard/"], check="look.md",
      approval="storyboard",
      replay={**{f"storyboard/{b}.jpg": f"storyboard/lookA_{b}.jpg" for b in ["01-01", "02-01", "03-01", "04-01", "05-01"]},
              "storyboard/prompts.json": "storyboard/prompts.json"}),
    S(id=14, name="Characters", plain="Writing who your characters are", stage="characters", skill="character-developer",
      kind="llm", after=[6, 13], outputs=["characters/"], check="characters-and-product.md",
      replay={"characters/bible.md": "characters/bible.md"}),
    S(id=15, name="Wardrobe", plain="Fixing what everyone wears", stage="characters", skill="costume-designer", kind="llm",
      after=[14], outputs=["locked.json"], check="characters-and-product.md", replay={"locked.json": "locked.json"}),
    S(id=16, name="Acting", plain="Directing each performance", stage="characters", skill="acting-director", kind="llm",
      after=[15], outputs=["characters/acting.md", "characters/"], check="characters-and-product.md",
      replay={"characters/acting.md": "characters/drafts.md"}),
    S(id=17, name="Product lock", plain="Fixing exactly how your product looks", stage="characters", skill="product-lock",
      kind="llm", after=[15], outputs=["product/product-bible.md"], check="characters-and-product.md"),
    S(id=18, name="Character reference images", plain="Making reference pictures of each character", stage="plates",
      skill="character-developer", references=["lira-image-prompts"], kind="image", after=[15, 16],
      outputs=["plates/characters/"], check="plates.md",
      replay={"plates/characters/ASHA.jpg": "plates/characters/ASHA_close.jpg",
              "plates/characters/ASHA_full.jpg": "plates/characters/ASHA_a.jpg",
              "plates/characters/NOOR.jpg": "plates/characters/NOOR_b.jpg"}),
    S(id=19, name="Locations", plain="Making reference pictures of each place", stage="plates", skill="lira-image-prompts",
      kind="image", after=[12, 13], outputs=["plates/locations/"], check="plates.md",
      replay={"plates/locations/path.jpg": "plates/locations/path_dusk_r3.jpg",
              "plates/locations/hilltop.jpg": "plates/locations/hilltop_night_r3.jpg"}),
    S(id=20, name="Props and product", plain="Making reference pictures of the product and props", stage="plates",
      skill="lira-image-prompts", references=["product-lock"], kind="image", after=[17], outputs=["plates/props/"],
      check="plates.md", replay={"plates/props/torch_lights.jpg": "plates/props/torch_r3.jpg"}),
    S(id=21, name="Plates to shots", plain="Matching references to shots", stage="shots", skill="shotlist-builder",
      kind="llm", after=[18, 19, 20], outputs=["shotlist/assets.md"], check="shot-plan.md"),
    S(id=22, name="Blocking", plain="Placing characters and camera", stage="shots", skill="shotlist-builder", kind="llm",
      after=[21], outputs=["shotlist/blocking.md"], check="shot-plan.md"),
    S(id=23, name="Shot prompts", plain="Writing every shot", stage="shots", skill="seedance-2-pro-director",
      references=["shotlist-builder"], kind="llm", after=[22], outputs=["shotlist/shots.json"], check="shot-plan.md",
      replay={"shotlist/shots.json": "shotlist/shots.json"}),
    S(id=24, name="Performance pass", plain="Adding performance to each shot", stage="shots", skill="acting-director",
      kind="llm", after=[23], outputs=[], check="shot-plan.md"),
    S(id=25, name="Costume pass", plain="Checking costumes shot by shot", stage="shots", skill="costume-designer",
      kind="llm", after=[24], outputs=[], check="shot-plan.md"),
    S(id=26, name="Brand safety and cost", plain="Checking brand safety and pricing the shots", stage="shots",
      skill="brief-intake", references=["director-eye"], kind="llm", after=[25], outputs=["safety.md", "cost-estimate.md"],
      check="brand-compliance.md", approval="cost"),
    S(id=27, name="Generate shots", plain="Filming every shot", stage="generate", skill="seedance-2-pro-director",
      kind="video", after=[26], outputs=["clips/"], check="shots.md", parallel=True),
    S(id=28, name="Final voices", plain="Recording final voices", stage="finish", skill="sound-designer", kind="voice",
      after=[27], outputs=["audio/final/voices/"], check="final-sound.md", skip_if="voice == 'wordless'"),
    S(id=29, name="Final sound", plain="Mixing music and sound", stage="finish", skill="sound-designer", kind="music",
      after=[27, 28], outputs=["audio/final/mix.wav"], check="final-sound.md"),
    S(id=30, name="Finish and export", plain="Assembling and exporting your film", stage="finish", skill="video-making",
      references=["colourist", "hook-writer"], kind="media", after=[29], outputs=["final/"], check="final-cut.md"),
]

BY_ID = {s.id: s for s in STEPS}
STOP_STEPS: dict[str, list[int]] = {}
for _s in STEPS:
    if _s.approval:
        STOP_STEPS.setdefault(_s.approval, []).append(_s.id)


def downstream(step_ids: set[int]) -> list[int]:
    """Every step that reads, directly or not, from the given steps (for change previews)."""
    out = set(step_ids)
    changed = True
    while changed:
        changed = False
        for s in STEPS:
            if s.id not in out and any(a in out for a in s.after):
                out.add(s.id)
                changed = True
    return sorted(out)
