"""ffmpeg recipes (docs/lld.md §8.4; skills/video-making/references/ffmpeg-recipes.md)."""
from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

FONT = next((p for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                         "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
                         "/System/Library/Fonts/Supplemental/Arial.ttf"] if Path(p).exists()), None)
SIZE = {"16:9": (1280, 720), "9:16": (720, 1280), "1:1": (1080, 1080), "4:5": (1080, 1350)}
FPS = 24


def ff(*args: str) -> None:
    r = subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"ffmpeg failed: {r.stderr.strip()[-400:]}")


def probe(path: Path) -> dict:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration:stream=codec_type,width,height,r_frame_rate", "-of", "json", str(path)],
                         capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    n, den = v["r_frame_rate"].split("/")
    return {"duration": float(d["format"]["duration"]), "width": v["width"], "height": v["height"],
            "fps": round(float(n) / float(den), 2), "audio": any(s["codec_type"] == "audio" for s in d["streams"])}


def frame(video: Path, at: float, out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    ff("-ss", f"{at:.2f}", "-i", str(video), "-frames:v", "1", "-q:v", "3", str(out))
    return out


def apply_lut(video: Path, cube: Path, out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    ff("-i", str(video), "-vf", f"lut3d=file='{cube}'", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-an", str(out))
    return out


def _fit(ratio: str) -> str:
    w, h = SIZE[ratio]
    # fill the frame (centre crop) so no letterbox appears in vertical cuts
    return f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1,fps={FPS},format=yuv420p"


def segment(video: Path, start: float, dur: float, ratio: str, out: Path) -> Path:
    ff("-ss", f"{start:.3f}", "-i", str(video), "-t", f"{dur:.3f}", "-vf", _fit(ratio), "-an",
       "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(out))
    return out


def retime_segment(video: Path, source_duration: float, duration: float, ratio: str, out: Path) -> Path:
    """Fit one uninterrupted take to a longer picture slot."""
    ff("-i", str(video), "-t", f"{duration:.3f}", "-vf",
       f"setpts={duration / source_duration:.8f}*PTS,{_fit(ratio)}", "-an",
       "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(out))
    return out


def card(lines: list[tuple[str, int]], dur: float, ratio: str, out: Path, backdrop: Path | None = None) -> Path:
    """Render brand-supplied text as pixels before encoding the end card."""
    from PIL import Image, ImageDraw, ImageFont, ImageOps

    w, h = SIZE[ratio]
    image = Image.new("RGB", (w, h), "#101630")
    if backdrop:
        photo = ImageOps.fit(Image.open(backdrop).convert("RGB"), (w, h), centering=(.63, .50))
        image = Image.blend(photo, image, .68)
    draw = ImageDraw.Draw(image)
    serif = next((font for font in (
        "/System/Library/Fonts/Supplemental/Georgia.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    ) if Path(font).exists()), FONT)
    content = []
    for index, (text, size) in enumerate((text, size) for text, size in lines if text):
        family = serif if index == 0 else FONT
        font = ImageFont.truetype(family, size) if family else ImageFont.load_default(size=size)
        while size > 14 and draw.textlength(text, font=font) > w * .84:
            size -= 1
            font = ImageFont.truetype(family, size) if family else ImageFont.load_default(size=size)
        content.append((text, font, size, ("#fff0d8", "#f3c889", "#e0e4ef")[min(index, 2)]))
    total = sum(size * 1.45 for _, _, size, _ in content)
    y = (h - total) / 2
    for text, font, size, color in content:
        draw.text((w / 2, y + size / 2), text, fill=color, font=font, anchor="mm")
        y += size * 1.45
    still = out.with_suffix(".png")
    image.save(still)
    try:
        ff("-loop", "1", "-i", str(still), "-t", f"{dur:.3f}", "-r", str(FPS),
           "-vf", "format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(out))
    finally:
        still.unlink(missing_ok=True)
    return out


def concat_with_audio(parts: list[Path], out: Path, audio: Path | None = None) -> Path:
    lst = out.with_suffix(".txt")
    lst.write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
    tmp = out.with_name(out.stem + "_v.mp4")
    ff("-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(tmp))
    dur = probe(tmp)["duration"]
    if audio and audio.exists():
        ff("-i", str(tmp), "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
           "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-t", f"{dur:.3f}", "-movflags", "+faststart", str(out))
    else:
        ff("-i", str(tmp), "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-map", "0:v", "-map", "1:a",
           "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(out))
    tmp.unlink()
    lst.unlink()
    return out


def has_ffmpeg() -> bool:
    return bool(shutil.which("ffmpeg") and shutil.which("ffprobe"))


def boundary_similarity(a: Path, b: Path) -> float:
    """F17: Pearson correlation of two frames at 64x36 greyscale (1.0 = same framing)."""
    import numpy as np
    from PIL import Image
    x = np.asarray(Image.open(a).convert("L").resize((64, 36)), dtype=float).ravel()
    y = np.asarray(Image.open(b).convert("L").resize((64, 36)), dtype=float).ravel()
    if x.std() == 0 or y.std() == 0:
        return 0.0
    return round(float(np.corrcoef(x, y)[0, 1]), 3)


def assemble(parts: list[tuple[Path, float]], cuts: list[tuple[str, float]], out: Path) -> list[float]:
    """Joins segments with the given cuts ('hard' or 'dissolve', seconds). Returns each part's start time."""
    inputs, filters = [], []
    for i, (p, _) in enumerate(parts):
        inputs += ["-i", str(p)]
        filters.append(f"[{i}:v]fps={FPS},settb=AVTB,setpts=PTS-STARTPTS,format=yuv420p[p{i}]")
    cur, length, starts = "[p0]", parts[0][1], [0.0]
    for i in range(1, len(parts)):
        kind, d = cuts[i - 1]
        lbl = f"[v{i}]"
        if kind == "dissolve" and d > 0:
            off = length - d
            filters.append(f"{cur}[p{i}]xfade=transition=fade:duration={d:.3f}:offset={off:.3f}{lbl}")
            starts.append(off)
            length += parts[i][1] - d
        else:
            filters.append(f"{cur}[p{i}]concat=n=2:v=1:a=0{lbl}")
            starts.append(length)
            length += parts[i][1]
        cur = lbl
    args = [*inputs, "-filter_complex", ";".join(filters), "-map", cur]
    args += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-an", str(out)]
    ff(*args)
    return starts


def mux(video: Path, audio: Path | None, out: Path) -> Path:
    dur = probe(video)["duration"]
    if audio and audio.exists():
        ff("-i", str(video), "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
           "-t", f"{dur:.3f}", "-movflags", "+faststart", str(out))
    else:
        ff("-i", str(video), "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-map", "0:v", "-map", "1:a",
           "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(out))
    return out


def audio_duration(path: Path) -> float:
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
         "stream=duration", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(result.stdout.strip())


def mix_audio(tracks: list[tuple[Path, float, float]], duration: float, out: Path) -> None:
    inputs, filters = [], []
    for i, (path, start, gain) in enumerate(tracks):
        inputs.extend(["-i", str(path)])
        filters.append(
            f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,"
            f"volume={gain},adelay={round(start * 1000)}:all=1[a{i}]"
        )
    labels = "".join(f"[a{i}]" for i in range(len(tracks)))
    filters.append(f"{labels}amix=inputs={len(tracks)}:normalize=0,alimiter=limit=0.95:level=0,apad[mix]")
    out.parent.mkdir(parents=True, exist_ok=True)
    scratch = out.with_suffix(".partial.wav")
    ff(*inputs, "-filter_complex", ";".join(filters), "-map", "[mix]", "-t", f"{duration:.3f}",
       "-c:a", "pcm_s24le", str(scratch))
    scratch.replace(out)
