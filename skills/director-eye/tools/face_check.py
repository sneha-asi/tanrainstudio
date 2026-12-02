"""Face match: compare faces in images or video frames with a character's master plate.

Backs checks S1-S3 (plates) and G3-G5 (shots). Prints one JSON verdict per target
in the shape of ../checks/verdict-format.md.

  python face_check.py --master plates/characters/ASHA_a.png --check-id S1 --threshold 0.5 a.png b.png
  python face_check.py --master ASHA_a.png --others NOOR_b.png --check-id G3 --threshold 0.45 clip.mp4

Pass every other character in the shot with --others: each face is assigned to the
character it matches best, so a character hidden behind another isn't scored
against the wrong face (a false fail found on the stargazing test, shot 01-01).

Pass = median similarity >= --threshold AND every sample >= --floor. Calibrated on the
stargazing test film (2 Dec 2026): same person 0.30-0.69 (low in dark, side-on frames),
a different person 0.05.

Needs: insightface, onnxruntime, opencv-python-headless (model buffalo_l downloads on first run).
"""
import argparse, json, subprocess, sys, tempfile, os, datetime
import numpy as np, cv2
from insightface.app import FaceAnalysis

_app = None
def app():
    global _app
    if _app is None:
        _app = FaceAnalysis(name="buffalo_l", providers=["CPUExecutionProvider"])
        _app.prepare(ctx_id=-1, det_size=(640, 640))
    return _app

def faces(path):
    img = cv2.imread(path)
    return sorted(app().get(img), key=lambda f: -(f.bbox[2]-f.bbox[0])*(f.bbox[3]-f.bbox[1]))

def emb(face):
    e = face.normed_embedding
    return e / np.linalg.norm(e)

def frames(video, n):
    d = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",video],capture_output=True,text=True).stdout)
    out = tempfile.mkdtemp()
    paths = []
    for i in range(n):
        t = d * (0.02 + 0.96 * i / max(n-1, 1))
        p = os.path.join(out, f"{i:02d}.png")
        subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",f"{t:.3f}","-i",video,"-frames:v","1",p])
        paths.append(p)
    return paths

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--master", required=True)
    ap.add_argument("--others", nargs="*", default=[], help="other characters' masters: a frame face closer to one of them is a mismatch")
    ap.add_argument("--check-id", default="S1"); ap.add_argument("--threshold", type=float, default=0.5)
    ap.add_argument("--floor", type=float, default=0.25, help="every sampled face must reach this (a different person scores ~0.05)")
    ap.add_argument("--frames", type=int, default=5)
    ap.add_argument("--min-face", type=int, default=48, help="faces smaller than this (px height) are too small to judge and are skipped")
    ap.add_argument("targets", nargs="+")
    a = ap.parse_args()
    m = faces(a.master)
    if not m: sys.exit(f"no face found in master {a.master}")
    ref = emb(m[0]); others = [emb(faces(o)[0]) for o in a.others if faces(o)]
    for t in a.targets:
        imgs = frames(t, a.frames) if t.lower().endswith((".mp4",".mov",".webm")) else [t]
        scores = []
        for p in imgs:
            fs = faces(p)
            # assign each face to the character it matches best; only faces assigned
            # to this character count (a hidden face is skipped, not failed)
            mine = []
            for f in fs:
                if f.bbox[3] - f.bbox[1] < a.min_face: continue
                e = emb(f); s = float(np.dot(ref, e))
                if all(s >= float(np.dot(o, e)) for o in others): mine.append(s)
            scores.append(max(mine) if mine else None)
        seen = [s for s in scores if s is not None]
        value = float(np.median(seen)) if seen else None
        # fewer than 2 judgeable faces is too little evidence: no verdict, hand to the VISION check
        ok = None if len(seen) < 2 else (value >= a.threshold and min(seen) >= a.floor)
        print(json.dumps({"stage": "plates" if a.check_id.startswith("S") else "shots", "target": t,
            "check_id": a.check_id, "method": "CODE", "severity": "BLOCK",
            "pass": ok,
            "value": None if value is None else round(value, 3), "threshold": a.threshold,
            "evidence": [t], "note": f"median vs threshold, every sample >= floor {a.floor}; per sample: {[None if s is None else round(s,3) for s in scores]}",
            "time": datetime.datetime.now().astimezone().isoformat(timespec="seconds")}))

if __name__ == "__main__":
    main()
