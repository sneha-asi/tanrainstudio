"""The brand form (docs/brand-experience.md#the-form): 2 required fields, every option with its default.

`None` means "decided later from the brief or brand kit" (e.g. tone comes from the kit), so the
harness never invents a creative choice here. Every default the brand didn't touch is recorded
as a default (check BR5).
"""
from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, HttpUrl, model_validator

MAX_LENGTH_S = 60
PLATFORM_RATIOS = {"Instagram Reels": ["9:16"], "TikTok": ["9:16"], "YouTube": ["16:9"], "YouTube Shorts": ["9:16"],
                   "LinkedIn": ["1:1"], "TV / web": ["16:9"]}
RATIOS = ["16:9", "9:16", "1:1", "4:5"]


class Disclaimer(BaseModel):
    text: str
    placement: Literal["end card", "bottom of screen", "both"] = "end card"


class Options(BaseModel):
    mode: Literal["assisted", "socratic"] = "assisted"
    length_s: int = Field(30, ge=6, le=MAX_LENGTH_S)
    platform: str = "Instagram Reels"
    aspect_ratios: list[str] | None = None          # None -> set by the platform
    quality: Literal["draft", "standard", "premium"] = "standard"
    cut_downs: list[int] = []
    story_style: Literal["emotional", "funny", "product-led", "inspirational", "educational"] | None = None
    tone: Literal["warm", "premium", "playful", "bold", "calm"] | None = None
    language: str = "English"
    key_message: str | None = None
    brand_name: str | None = Field(None, max_length=100)
    call_to_action: str | None = None
    cast: Literal["suggest", "describe", "upload", "no people"] = "suggest"
    cast_description: str | None = None
    face_consent: bool = False
    product_display: Literal["hero", "in use", "subtle", "not at all"] = "in use"
    label_readable: bool = True
    use_brand_colours: bool = True
    voice: Literal["voiceover", "characters speak", "wordless"] = "voiceover"
    audio_source: Literal["elevenlabs", "seedance"] = "elevenlabs"
    voice_ids: dict[str, str] = Field(default_factory=dict)
    music_mood: str | None = None
    hook: bool = True
    captions: bool = True
    end_card: bool = True
    watermark: bool = False
    thumbnail: bool = True
    disclaimer: Disclaimer | None = None
    things_to_avoid: list[str] = []
    budget_cap_usd: float | None = None
    retries_per_shot: int = Field(3, ge=1, le=3)

    @model_validator(mode="after")
    def _ratios(self):
        if self.aspect_ratios is None:
            self.aspect_ratios = PLATFORM_RATIOS.get(self.platform, ["16:9"])
        bad = [r for r in self.aspect_ratios if r not in RATIOS]
        if bad:
            raise ValueError(f"aspect ratios we can't export: {bad}")
        return self


class Brand(BaseModel):
    kit: str | None = None
    website: HttpUrl | None = None


class BrandForm(BaseModel):
    idea: str = Field(min_length=3)
    brand: Brand
    options: Options = Options()

    @model_validator(mode="after")
    def _brand_given(self):
        if not (self.brand.kit or self.brand.website):
            raise ValueError("a brand kit or a website link is required")
        return self


def defaults_used(raw_options: dict) -> list[str]:
    """Which options the brand left at their default (shown back to them, check BR5)."""
    return [k for k in Options.model_fields if k not in raw_options]
