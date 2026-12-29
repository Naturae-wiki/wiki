"""Winding of a material arm, and an arm made of nested oval orbits.

First three panels: a line of stars, straight at the start, after 0, 0.05 and 0.25 billion years
of rotation at 220 km/s at every radius (drawn from 3 to 12 kpc, anticlockwise rotation). Fourth
panel: 19 oval orbits, each turned a little with respect to the next inside it; the arms are
where they crowd. Used by content/extragalactic-astronomy/galaxy-types/spiral-arms-and-density-waves.md.
"""
import sys
from math import cos, log, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY

KMS = 1.02271  # kpc per Gyr in 1 km/s
S = 6.6        # pixels per kpc
d = Diagram(740, 235)


def pt(cx, r, phi):
    return cx + S * r * cos(phi), 105 - S * r * sin(phi)


for cx, t, name in ((92, 0, "start"), (277, 0.05, "50 million years"), (462, 0.25, "250 million years")):
    for r in (3, 12):
        d.line([pt(cx, r, k * pi / 24) for k in range(49)], color=GREY, lw=0.8)
    for side in (0, pi):
        pts, r = [], 3.0
        while r < 12.01:
            pts.append(pt(cx, r, pi / 4 + side + 220 * KMS * t / r))
            r += max(0.03, min(0.5, 0.12 * r * r / (220 * KMS * t + 1e-9)))
        d.line(pts, color=RED if side else INK, lw=2.2, dash="5 3" if side else None)
    d.text(cx, 210, name, size=13)
arc = [pt(92, 13.4, a * pi / 180) for a in range(100, 136, 7)]
d.line(arc, color=INK, arrow=True)
CX = 648
for i in range(19):
    a = 2.2 * 1.095 ** i
    phi0 = -log(a / 2.2) / 0.45
    d.line([pt(CX, a * (1 + 0.15 * cos(2 * (k * pi / 24 - phi0))), k * pi / 24) for k in range(49)], color=BLUE, lw=1)
d.text(CX, 210, "nested oval orbits", size=13)
d.save(__file__)
