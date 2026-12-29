"""Laplace resonance of Io, Europa and Ganymede: where the third moon is at each conjunction.

Orbit radii are to scale (422, 671 and 1070 thousand km). The Laplace angle
lambda_I - 3 lambda_E + 2 lambda_G = 180 degrees fixes the positions: when Io and Europa line up,
Ganymede is 90 degrees away; when Europa and Ganymede line up, Io is on the far side of Jupiter.
Used by content/planetary-science/magnetospheres-and-tides/mean-motion-resonances-among-satellites.md.
"""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(720, 380)
S = 0.13  # pixels per 1000 km
moons = [("Io", 422, RED), ("Europa", 671, BLUE), ("Ganymede", 1070, GREEN)]


def panel(cx, cy, angles, title):
    d.text(cx, 22, title, size=14, bold=True)
    for name, a, col in moons:
        d.node(cx, cy, r=a * S, fill="none", stroke=GREY, lw=1)
    d.node(cx, cy, "J", r=14, fill=PALE["ochre"])
    for (name, a, col), ang in zip(moons, angles):
        x = cx + a * S * math.cos(math.radians(ang))
        y = cy - a * S * math.sin(math.radians(ang))
        d.node(x, y, r=7, fill=col, stroke=INK)
        dx = {0: 0, 90: 0, 180: 0}[ang % 360]
        if ang % 360 == 90:
            d.text(x + 12, y - 2, name, size=13, anchor="start")
        elif ang % 360 == 180:
            d.text(x, y + 20, name, size=13)
        else:
            d.text(x, y - 18 if name != "Europa" else y + 20, name, size=13)
    d.line([(cx + 16, cy), (cx + 1070 * S + 14, cy)], color=GREY, dash="4 3")


panel(185, 200, [0, 0, 90], "Io–Europa conjunction")
panel(540, 200, [180, 0, 0], "Europa–Ganymede conjunction")
d.text(360, 360, "Laplace angle  λ(Io) − 3 λ(Europa) + 2 λ(Ganymede) = 180°", size=14)
d.save(__file__)
