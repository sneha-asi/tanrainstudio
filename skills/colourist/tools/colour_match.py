"""Match a shot's colour to its beat target and write the correction as a 3D LUT (.cube).

Moves the shot's Lab mean and spread toward the target's (Reinhard colour transfer),
at --strength (0 = untouched, 1 = full match). The LUT is applied with ffmpeg, so the
correction is one file per shot that can be inspected, reused or dropped.

  python colour_match.py clips/02-01.mp4 storyboard/lookA_02-01.png --cube grade/02-01.cube --strength 0.6
  ffmpeg -i clips/02-01.mp4 -vf lut3d=grade/02-01.cube -c:a copy graded/02-01.mp4

This is shot matching, not the creative grade: the person grades the final film.
"""
import argparse, os
import numpy as np
from colour_stats import frame_paths, lab_pixels, lab_to_srgb, srgb_to_lab

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("shot"); ap.add_argument("target")
    ap.add_argument("--cube", required=True); ap.add_argument("--strength", type=float, default=0.6)
    ap.add_argument("--size", type=int, default=33)
    a = ap.parse_args()
    s, t = lab_pixels(frame_paths(a.shot)), lab_pixels(frame_paths(a.target))
    ms, ss, mt, st = s.mean(0), s.std(0) + 1e-6, t.mean(0), t.std(0) + 1e-6
    n = a.size; g = np.linspace(0, 1, n)
    b_, g_, r_ = np.meshgrid(g, g, g, indexing="ij")          # .cube order: red fastest
    rgb = np.stack([r_, g_, b_], -1).reshape(-1, 3) * 255
    lab = srgb_to_lab(rgb)
    moved = (lab - ms) / ss * st + mt
    lab2 = lab + a.strength * (moved - lab)
    lab2[:, 0] = np.clip(lab2[:, 0], 0, 100)
    out = lab_to_srgb(lab2)
    os.makedirs(os.path.dirname(a.cube) or ".", exist_ok=True)
    with open(a.cube, "w") as f:
        f.write(f"TITLE \"match {os.path.basename(a.shot)}\"\nLUT_3D_SIZE {n}\n")
        f.writelines(f"{r:.6f} {g:.6f} {b:.6f}\n" for r, g, b in out)
    print(f"wrote {a.cube}: L {ms[0]:.1f}->{mt[0]:.1f}, a {ms[1]:.1f}->{mt[1]:.1f}, b {ms[2]:.1f}->{mt[2]:.1f} at strength {a.strength}")

if __name__ == "__main__":
    main()
