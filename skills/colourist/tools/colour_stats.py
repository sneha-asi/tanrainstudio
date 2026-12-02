"""Measure colour per shot and compare it with its target and its neighbours.

Backs checks G19-G20 (shots) and F7 (final cut). Colour is measured in CIE Lab on
sampled frames: L = brightness, a = green-red, b = blue-yellow. Distances are
CIE76 Delta E (about 2.3 = just noticeable; above 10 = clearly different).

  python colour_stats.py --pairs clips/02-01.mp4=storyboard/lookA_02-01.png ...   # shot vs its beat target
  python colour_stats.py --cuts clips/01.mp4 clips/02.mp4 ...                     # jumps at each cut

Needs: numpy, pillow, ffmpeg.
"""
import argparse, json, subprocess, tempfile, os, datetime
import numpy as np
from PIL import Image

def srgb_to_lab(rgb):
    c = rgb / 255.0
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ M.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)

def lab_to_srgb(lab):
    fy = (lab[..., 0] + 16) / 116; fx = fy + lab[..., 1] / 500; fz = fy - lab[..., 2] / 200
    f = np.stack([fx, fy, fz], -1)
    xyz = np.where(f ** 3 > 0.008856, f ** 3, (f - 16 / 116) / 7.787) * np.array([0.95047, 1.0, 1.08883])
    Mi = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]])
    c = np.clip(xyz @ Mi.T, 0, 1)
    return np.where(c <= 0.0031308, 12.92 * c, 1.055 * c ** (1 / 2.4) - 0.055)

def frame_paths(path, n=5, at=None):
    if not path.lower().endswith((".mp4", ".mov", ".webm")): return [path]
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True).stdout)
    ts = at if at is not None else [d * (0.05 + 0.9 * i / max(n - 1, 1)) for i in range(n)]
    out = tempfile.mkdtemp(); ps = []
    for i, t in enumerate(ts):
        t = min(max(t if t >= 0 else d + t, 0), d - 0.05)
        p = os.path.join(out, f"{i}.png")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t:.3f}", "-i", path, "-frames:v", "1", p]); ps.append(p)
    return ps

def lab_pixels(paths):
    px = [np.asarray(Image.open(p).convert("RGB").resize((320, 180)), dtype=np.float64).reshape(-1, 3) for p in paths]
    return srgb_to_lab(np.concatenate(px))

def stats(lab):
    return {"L": round(float(lab[:, 0].mean()), 1), "a": round(float(lab[:, 1].mean()), 1), "b": round(float(lab[:, 2].mean()), 1),
            "contrast": round(float(lab[:, 0].std()), 1)}

def de(s, t): return round(float(np.sqrt((s["L"] - t["L"]) ** 2 + (s["a"] - t["a"]) ** 2 + (s["b"] - t["b"]) ** 2)), 1)

def out(check, target, sev, ok, value, thr, note, ev):
    print(json.dumps({"stage": "final-cut" if check.startswith("F") else "shots", "target": target, "check_id": check, "method": "CODE",
        "severity": sev, "pass": ok, "value": value, "threshold": thr, "evidence": ev, "note": note,
        "time": datetime.datetime.now().astimezone().isoformat(timespec="seconds")}))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pairs", nargs="*", default=[], help="shot=target image")
    ap.add_argument("--cuts", nargs="*", default=[], help="clips in edit order")
    ap.add_argument("--target-de", type=float, default=12.0); ap.add_argument("--cut-de", type=float, default=10.0)
    a = ap.parse_args()
    for pair in a.pairs:
        shot, tgt = pair.split("=")
        s, t = stats(lab_pixels(frame_paths(shot))), stats(lab_pixels(frame_paths(tgt)))
        d = de(s, t)
        out("G19", shot, "WARN", d <= a.target_de, d, a.target_de, f"shot {s} vs beat target {t}", [shot, tgt])
    for x, y in zip(a.cuts, a.cuts[1:]):
        s = stats(lab_pixels(frame_paths(x, at=[-0.3]))); t = stats(lab_pixels(frame_paths(y, at=[0.1])))
        d = de(s, t)
        out("F7", f"{os.path.basename(x)}|{os.path.basename(y)}", "WARN", d <= a.cut_de, d, a.cut_de,
            f"last frame {s} -> next first frame {t}; a planned light change (set in colour-targets) may exceed this", [x, y])

if __name__ == "__main__":
    main()
