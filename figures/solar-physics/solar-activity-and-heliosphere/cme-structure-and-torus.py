"""Left: sketch of the three-part structure of a coronal mass ejection behind a coronagraph's occulting disc,
with the shock of a fast event. Right: decay index n = 3z^2/(z^2+d^2) of the horizontal field above two
opposite polarities 2d apart, with the torus-instability threshold 3/2 reached at z = d.
Used by content/solar-physics/solar-activity-and-heliosphere/coronal-mass-ejections.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import math
from diagram import Diagram, INK, RED, BLUE, OCHRE, GREY, PALE

d = Diagram(740, 380)
d.text(150, 18, "Parts of a CME", bold=True)
cx, cy = 130, 330


def bubble(r, a):
    """Teardrop from the Sun: circle of radius r centred a above the disc, joined by tangents to the origin."""
    t = math.acos(r / a)
    p = [(cx + r * math.cos(math.radians(k)), cy - a - r * math.sin(math.radians(k)))
         for k in [-90 + math.degrees(t) + i * (360 - 2 * math.degrees(t)) / 24 for i in range(25)]]
    return [(cx, cy)] + p + [(cx, cy)]


def fill(pts, col, stroke, lw):
    d.shapes.append('<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) +
                    f' Z" fill="{col}" stroke="{stroke}" stroke-width="{lw}"/>')


sh = [(cx + 118 * math.cos(math.radians(k)), cy - 180 - 118 * math.sin(math.radians(k))) for k in range(-10, 191, 10)]
d.line(sh, color=INK, lw=1.6, dash="6 4")
fill(bubble(96, 172), PALE["ochre"], OCHRE, 1.5)
fill(bubble(78, 168), "#ffffff", OCHRE, 1.5)
fill(bubble(22, 118), PALE["red"], RED, 1.5)
d.node(cx, cy, r=44, fill="#d6d1ca", stroke=GREY)
d.node(cx, cy, r=18, fill="#ffffff", stroke=INK)
for y, x0, s in ((62, 212, "shock"), (100, 196, "bright front"), (160, 185, "dark cavity:"), (205, 156, "bright core:"),
                 (300, 165, "occulting disc"), (330, 150, "edge of the Sun")):
    d.line([(272, y), (x0, y)], color=GREY, lw=1, dash="2 3")
    d.text(276, y, s, size=13, anchor="start")
d.text(276, 176, "flux rope", size=13, anchor="start")
d.text(276, 221, "often a filament", size=13, anchor="start")
d.lines, tmp = d.lines[:1], d.lines[1:]
d.shapes += tmp

f = d.axes(455, 320, 250, 250, [(0, "0"), (1 / 3, "1"), (2 / 3, "2"), (1, "3")],
           [(0, "0"), (1 / 3, "1"), (.5, "1.5"), (2 / 3, "2"), (1, "3")], "height z / half-separation d")
d.text(580, 18, "Decay of the field that holds the rope", bold=True)
d.text(455, 50, "decay index n", size=13)
x0, y0 = f(1 / 3, 1)
d.box(x0, y0, f(1, 0)[0] - x0, 250, fill=PALE["red"], stroke="none", lw=0)
d.lines, d.shapes = [d.lines[0], d.shapes.pop()] + d.lines[1:], d.shapes
Z = [i * .1 for i in range(31)]
d.line([f(z / 3, z * z / (z * z + 1)) for z in Z], color=BLUE, lw=2.4)
d.line([f(0, .5), f(1, .5)], color=INK, lw=1.3, dash="6 4")
d.text(x0 - 8, 105, "stable", size=13, anchor="end")
d.text(x0 + 88, 292, "unstable", size=13, color=RED)
d.save(__file__)
