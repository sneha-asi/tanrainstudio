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


def _txt(s: str) -> str:
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace("%", "\\%")


def card(lines: list[tuple[str, int]], dur: float, ratio: str, out: Path, bg: str = "0x101018") -> Path:
    """End card: brand line(s) on a plain background. Text only from the brief (CTA, disclaimer)."""
    w, h = SIZE[ratio]
    filters = []
    y = h // 2 - sum(s for _, s in lines)
    for text, size in lines:
        if FONT and text:
            filters.append(f"drawtext=fontfile={FONT}:text='{_txt(text)}':fontcolor=white:fontsize={size}:x=(w-text_w)/2:y={y}")
        y += int(size * 1.8)
    vf = ",".join(filters + ["format=yuv420p"])
    ff("-f", "lavfi", "-i", f"color=c={bg}:s={w}x{h}:r={FPS}:d={dur:.3f}", "-vf", vf,
       "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(out))
    return out


def concat_with_audio(parts: list[Path], out: Path, audio: Path | None = None) -> Path:
    lst = out.with_suffix(".txt")
    lst.write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
    tmp = out.with_name(out.stem + "_v.mp4")
    ff("-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(tmp))
    dur = probe(tmp)["duration"]
    if audio and audio.exists():
        ff("-i", str(tmp), "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
           "-af", "apad,loudnorm=I=-14:TP=-1.5:LRA=11", "-t", f"{dur:.3f}", "-movflags", "+faststart", str(out))
    else:
        ff("-i", str(tmp), "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-map", "0:v", "-map", "1:a",
           "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(out))
    tmp.unlink()
    lst.unlink()
    return out


def has_ffmpeg() -> bool:
    return bool(shutil.which("ffmpeg") and shutil.which("ffprobe"))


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
