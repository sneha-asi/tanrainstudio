"""Cost (docs/lld.md §10): range after the form, estimate and maximum at the cost stop, spend tracking.

Prices: live mode asks Higgsfield's free estimate endpoint per request; replay reads the per-second
rates recorded in skills/tool-stack/references/higgsfield-api.md (checked 2 Dec 2026). The bill is
credits used x 1.10 (docs/pricing.md).
"""
from __future__ import annotations

import math
import re
from functools import lru_cache
from pathlib import Path

QUALITY = {"draft": "480p", "standard": "720p", "premium": "1080p"}
EXPECTED_ATTEMPTS = 1.5
MIN_S, MAX_S = 4, 15     # Seedance clip length range


@lru_cache(maxsize=2)
def rates(skills_dir: str) -> dict:
    md = (Path(skills_dir) / "tool-stack" / "references" / "higgsfield-api.md").read_text()
    line = next(l for l in md.splitlines() if "reference-to-video" in l and "Per output second" in l)
    per_s = {res: float(p) for res, p in re.findall(r"(\d+p|4k) \$([\d.]+)", line)}
    img = float(re.search(r"soul/v2/standard.*?\$([\d.]+) per image", md).group(1))
    edit = float(re.search(r"kling-image/v4.0/edit.*?\$([\d.]+) per image", md).group(1))
    return {"video_per_s": per_s, "image": img, "edit": edit}


def billed_seconds(dur: float) -> int:
    return min(MAX_S, max(MIN_S, math.ceil(dur)))


def shot_price(dur: float, quality: str, skills_dir: Path) -> float:
    return round(billed_seconds(dur) * rates(str(skills_dir))["video_per_s"][QUALITY[quality]], 4)


def range_after_form(length_s: int, quality: str, skills_dir: Path) -> list[float]:
    shots = max(1, round(length_s / 5.5))
    per = shot_price(length_s / shots, quality, skills_dir)
    images = 30 * rates(str(skills_dir))["edit"]
    low = shots * per + images * 0.5
    high = shots * per * EXPECTED_ATTEMPTS * 2 + images
    return [round(low, 2), round(high, 2)]


def estimate(prompts: list[dict], quality: str, skills_dir: Path, attempts_max: int = 3) -> dict:
    per = [{"beat": p["beat"], "seconds": billed_seconds(p["dur"]), "price": shot_price(p["dur"], quality, skills_dir)}
           for p in prompts]
    est = round(sum(x["price"] for x in per), 2)
    return {"shots": per, "estimate": est, "maximum": round(est * attempts_max, 2), "quality": QUALITY[quality],
            "bill_estimate": round(est * 1.10, 2)}
