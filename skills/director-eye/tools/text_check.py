"""Stray-text detector: fails any image or video frame that shows readable text
the shot doesn't call for (AI models invent labels, numbers and signage).

Backs checks S21 (plates) and G18 (shots). Allowed text (e.g. the product label
from the product bible) is passed with --allow and is ignored when found.

  python text_check.py --check-id S21 plate.png
  python text_check.py --check-id G18 --frames 5 --allow "TANRAIN" clip.mp4

Needs: rapidocr-onnxruntime.
"""
import argparse, json, datetime, subprocess, tempfile, os
from rapidocr_onnxruntime import RapidOCR

def frames(video, n):
    d = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",video],capture_output=True,text=True).stdout)
    out = tempfile.mkdtemp(); paths = []
    for i in range(n):
        p = os.path.join(out, f"{i:02d}.png")
        subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",f"{d*(0.02+0.96*i/max(n-1,1)):.3f}","-i",video,"-frames:v","1",p])
        paths.append(p)
    return paths

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check-id", default="S21"); ap.add_argument("--frames", type=int, default=5)
    ap.add_argument("--min-conf", type=float, default=0.6); ap.add_argument("--allow", nargs="*", default=[])
    ap.add_argument("targets", nargs="+"); a = ap.parse_args()
    ocr = RapidOCR(); allow = [s.lower() for s in a.allow]
    for t in a.targets:
        imgs = frames(t, a.frames) if t.lower().endswith((".mp4",".mov",".webm")) else [t]
        found = []
        for p in imgs:
            res, _ = ocr(p)
            for _box, txt, conf in res or []:
                txt = txt.strip()
                if float(conf) >= a.min_conf and sum(c.isalnum() for c in txt) >= 2 and not any(w in txt.lower() for w in allow):
                    found.append(txt)
        print(json.dumps({"stage": "plates" if a.check_id.startswith("S") else "shots", "target": t,
            "check_id": a.check_id, "method": "CODE", "severity": "BLOCK", "pass": not found,
            "value": len(found), "threshold": 0, "evidence": [t],
            "note": ("stray text: " + "; ".join(sorted(set(found)))) if found else "no stray text",
            "time": datetime.datetime.now().astimezone().isoformat(timespec="seconds")}))

if __name__ == "__main__":
    main()
