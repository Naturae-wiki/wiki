"""Parts of a spiral galaxy, and why its gas forms a disc.

Left: schematic edge-on section with bulge, stellar disc, wider layer of atomic gas, stellar halo
with globular clusters and dark halo (not to scale). Right: energy per unit mass on circular and
non-circular orbits of fixed angular momentum L = 2000 kpc km/s in a galaxy with a flat rotation
curve of 200 km/s, E = V^2 ln(r/10 kpc) + L^2/(2 r^2), in units of V^2. Gas that radiates energy
but keeps L ends on the circular orbit of radius L/V = 10 kpc, the page's worked example.
Used by content/extragalactic-astronomy/galaxy-types/spiral-galaxies.md.
"""
import sys
from math import cos, log, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(720, 330)


def ellipse(cx, cy, a, b, **kw):
    d.line([(cx + a * cos(t * pi / 24), cy + b * sin(t * pi / 24)) for t in range(49)], **kw)


CX, CY = 165, 165
ellipse(CX, CY, 155, 132, color=GREY, dash="6 5")
ellipse(CX, CY, 96, 88, color=OCHRE, dash="2 4")
for x, y in ((-60, -52), (-30, -70), (18, -66), (52, -40), (-72, 30), (-40, 58), (12, 74), (62, 44), (28, 48), (-44, -28)):
    d.node(CX + x, CY + y, r=2.5, fill=OCHRE, stroke=OCHRE)
d.box(CX - 138, CY - 2.5, 276, 5, fill=BLUE, stroke="none", lw=0)
d.box(CX - 88, CY - 6, 176, 12, fill=PALE["red"], stroke=RED, r=6)
d.node(CX, CY, r=19, fill=PALE["ochre"], stroke=RED)
d.text(CX, CY - 28, "bulge", size=13)
d.text(CX + 56, CY - 18, "stellar disc", size=12, color=RED)
d.text(CX - 118, CY + 16, "gas", size=13, color=BLUE)
d.text(CX, CY + 100, "stellar halo, globular clusters", size=13, color=OCHRE)
d.text(CX, CY + 146, "dark halo", size=13, color=GREY)

X, Y, W, H = 425, 270, 270, 225
RMAX, E0, E1 = 120.0, 0.0, 3.0
at = d.axes(X, Y, W, H, [(r / RMAX, r) for r in (0, 10, 50, 100)], [(e / 3, e) for e in range(4)],
            "radius (kpc)")
d.text(X - 30, Y - H - 16, "energy per unit mass / V²", size=13, anchor="start")


def e(r):
    return log(r / 10) + 50 / r**2


def px(r, en):
    return X + W * r / RMAX, Y - H * (en - E0) / (E1 - E0)


rs = [4.35, 4.6, 5, 5.5, 6, 7, 8, 9, 10, 11, 12, 14, 17, 21, 26, 33, 42, 54, 70, 90, 120]
d.line([px(r, e(r)) for r in rs], color=RED, lw=2)
start, end = px(100, e(100)), px(10, 0.5)
d.node(*start, r=5, fill=INK)
d.node(*end, r=5, fill=INK)
d.line([(start[0], start[1] + 9), (start[0], end[1] - 0)], color=GREY, dash="4 4")
d.line([(start[0], end[1]), (end[0] + 9, end[1])], color=GREY, dash="4 4", arrow=True)
d.text(start[0] + 4, start[1] - 28, "gas starts here", size=13)
d.text(start[0] - 8, (start[1] + end[1]) / 2 + 20, "energy", size=13, anchor="end")
d.text(start[0] - 8, (start[1] + end[1]) / 2 + 36, "radiated", size=13, anchor="end")
d.text(end[0] + 16, end[1] + 16, "circular orbit, 10 kpc", size=13, anchor="start")
d.save(__file__)
