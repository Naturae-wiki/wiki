"""Schematic drawings of an FR II and an FR I radio galaxy, each with the run of radio
brightness along its axis (schematic curves). Used by the page radio-galaxies."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, GREY, PALE

d = Diagram(800, 470)
cx = 400


def ell(x, y, a, b, fill, stroke=INK, dash=""):
    d.shapes.append(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{fill}" stroke="{stroke}"'
                    f'{" stroke-dasharray=" + chr(34) + dash + chr(34) if dash else ""}/>')


def path(p, fill, stroke=INK, lw=1.2):
    d.shapes.append(f'<path d="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{lw}"/>')


def profile(y0, f):
    d.line([(90, y0), (710, y0)], color=GREY, lw=1)
    d.line([(x, y0 - f((x - cx) / 300)) for x in range(90, 711, 2)], color=RED, lw=2)


# FR II
y = 95
for s in (-1, 1):
    X = lambda u: cx + s * u
    path(f"M{X(60)} {y} C{X(110)} {y-55} {X(250)} {y-50} {X(300)} {y} C{X(250)} {y+50} {X(110)} {y+55} {X(60)} {y} Z", PALE["blue"])
    path(f"M{X(4)} {y-1} L{X(286)} {y-4} L{X(286)} {y+4} L{X(4)} {y+1} Z", OCHRE, OCHRE, .5)
    ell(X(289), y, 9, 13, RED)
ell(cx, y, 40, 27, PALE["grey"])
d.node(cx, y, r=4, fill=INK)
d.text(20, 20, "FR II: edge-brightened", bold=True, size=16, anchor="start")
d.text(cx, y - 41, "host galaxy", size=13)
d.text(585, y - 28, "lobe", size=14)
d.text(585, y + 15, "jet", size=14)
d.text(714, y, "hotspot", size=14, anchor="start")
d.text(cx, y + 41, "core", size=13)
g = lambda u, m, w: math.exp(-((u - m) / w) ** 2)
profile(212, lambda u: 14 * g(u, 0, .03) + 44 * (g(u, .96, .025) + g(u, -.96, .025))
        + (9 if .25 < abs(u) < .98 else 0))
d.text(cx, 226, "brightness along the axis", size=13, color=RED)

# FR I
y = 330
for s in (-1, 1):
    X = lambda u: cx + s * u
    path(f"M{X(55)} {y-7} C{X(120)} {y-20} {X(170)} {y-50} {X(300)} {y-42} C{X(325)} {y-15} {X(300)} {y+15} {X(290)} {y+38} C{X(190)} {y+42} {X(120)} {y+22} {X(55)} {y+7} Z", PALE["blue"])
    path(f"M{X(4)} {y-1} L{X(75)} {y-8} L{X(150)} {y-20} L{X(150)} {y+20} L{X(75)} {y+8} L{X(4)} {y+1} Z", OCHRE, OCHRE, .5)
ell(cx, y, 40, 27, PALE["grey"])
d.node(cx, y, r=4, fill=INK)
d.text(20, 256, "FR I: edge-darkened", bold=True, size=16, anchor="start")
d.text(cx, y - 41, "host galaxy", size=13)
d.text(cx, y + 41, "core", size=13)
d.text(625, y, "fading plume", size=14)
d.line([(490, y + 50), (500, y + 16)], lw=1)
d.text(486, y + 58, "bright, widening jet", size=13, anchor="start")
profile(440, lambda u: 18 * g(u, 0, .02) + 38 * g(abs(u), .16, .07) + 24 * math.exp(-abs(u) / .35) * (abs(u) > .1 or abs(u) / .1))
d.text(cx, 455, "brightness along the axis", size=13, color=RED)
d.save(__file__)
