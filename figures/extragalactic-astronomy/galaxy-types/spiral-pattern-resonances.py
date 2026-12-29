"""Resonance diagram for a two-armed pattern in a galaxy with a flat rotation curve of 220 km/s.

Curves: angular speed W = V/R and W -+ k/2 with epicyclic frequency k = sqrt(2) W. A pattern turning
at 20 km/s/kpc meets them at 3.2, 11.0 and 18.8 kpc (page's worked example).
Used by content/extragalactic-astronomy/galaxy-types/spiral-arms-and-density-waves.md.
"""
import sys
from math import sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, GREY

V, WP, RM, WM = 220.0, 20.0, 24.0, 80.0
d = Diagram(620, 350)
X, Y, W, H = 60, 300, 530, 250
d.axes(X, Y, W, H, [(r / RM, r) for r in range(0, 25, 4)], [(w / WM, w) for w in range(0, 81, 20)],
       "radius (kpc)")
d.text(X - 40, 22, "angular speed (km/s per kpc)", size=13, anchor="start")


def px(r, w):
    return X + W * r / RM, Y - H * w / WM


for f, col, dash in ((1, INK, None), (1 - 1 / sqrt(2), BLUE, "7 4"), (1 + 1 / sqrt(2), GREEN, "2 4")):
    r0 = max(1.0, f * V / WM)
    d.line([px(r0 * (RM / r0) ** (i / 30), f * V / (r0 * (RM / r0) ** (i / 30))) for i in range(31)], color=col, lw=2.2, dash=dash)
    r = f * V / WP
    d.node(*px(r, WP), r=5, fill=col)
    d.line([px(r, WP), px(r, 0)], color=GREY, dash="3 3", lw=1)
d.line([px(0, WP), px(RM, WP)], color=RED, lw=1.8)
d.text(*px(5.4, 16.3), "pattern speed 20", size=13, color=RED, anchor="start")
d.text(*px(4.1, 62), "Ω", size=14, anchor="start")
d.text(*px(8.2, 53), "Ω + κ/2", size=14, color=GREEN, anchor="start")
d.text(*px(14.2, 9), "Ω − κ/2", size=14, color=BLUE)
for r, s in ((3.22, "inner"), (11, "corotation"), (18.78, "outer")):
    d.text(*px(r + 0.4, 24.5), s, size=13, anchor="start")
d.save(__file__)
