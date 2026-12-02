"""Colour measurement (colourist): mean CIE Lab of an image or video frame, and ΔE76 between two."""
from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image


def lab_of_rgb(rgb: np.ndarray) -> np.ndarray:
    c = rgb.astype(np.float64) / 255.0
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    m = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c.reshape(-1, 3) @ m.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    L = 116 * f[:, 1] - 16
    a = 500 * (f[:, 0] - f[:, 1])
    b = 200 * (f[:, 1] - f[:, 2])
    return np.stack([L, a, b], axis=1)


def mean_lab(path: Path) -> list[float]:
    img = Image.open(path).convert("RGB")
    img.thumbnail((256, 256))
    return [round(float(x), 2) for x in lab_of_rgb(np.asarray(img)).mean(axis=0)]


def delta_e(a, b) -> float:
    return round(float(np.linalg.norm(np.array(a) - np.array(b))), 2)
