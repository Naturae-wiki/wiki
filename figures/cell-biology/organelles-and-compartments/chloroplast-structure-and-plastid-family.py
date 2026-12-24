"""Chloroplast compartments in section, and the main conversions between types of plastid.

Used by content/cell-biology/organelles-and-compartments/chloroplasts-and-plastids.md.
"""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE, PAPER

fig = Svg(660, 510, font=14)
CX, CY = 215, 134


def ellipse(cx, cy, a, b, n=48):
    return [(cx + a * cos(2 * pi * i / n), cy + b * sin(2 * pi * i / n)) for i in range(n)]


fig.text(20, 24, "a  Chloroplast (section)", 15, anchor="start", weight="bold")
fig.path(ellipse(CX, CY, 192, 88), INK, 2.4, fill=PAPER, close=True)
fig.path(ellipse(CX, CY, 181, 78), INK, 1.8, fill="#e9efdf", close=True)
# grana (stacks of flat sacs) and the stroma thylakoids that join them
STEP, HALF = 9, 22
grana = [(90, 4, 122), (160, 7, 128), (235, 6, 122), (308, 5, 134)]   # centre x, sacs, centre y
tops = {}
for x, n, y in grana:
    tops[x] = [y + (i - (n - 1) / 2) * STEP for i in range(n)]
for (x1, a), (x2, b) in (((90, 1), (160, 2)), ((90, 3), (160, 5)), ((160, 1), (235, 1)),
                         ((160, 5), (235, 5)), ((235, 2), (308, 0)), ((235, 5), (308, 4))):
    fig.line(x1 + HALF, tops[x1][a], x2 - HALF, tops[x2][b], GREEN, 5)
    fig.line(x1 + HALF, tops[x1][a], x2 - HALF, tops[x2][b], PAPER, 1.6)
for x, ys in tops.items():
    for y in ys:
        fig.rect(x - HALF, y - 3.2, 2 * HALF, 6.4, PAPER, GREEN, 2, rx=3)
fig.path(ellipse(125, 183, 24, 9, 24), OCHRE, 1.8, fill="#f3e6c8", close=True)
fig.circle(272, 80, 7, stroke=BLUE, width=2)
fig.circle(210, 194, 7, stroke=BLUE, width=2)

labels = [(54, "outer envelope membrane", CX + 141, CY - 60), (82, "inner envelope membrane", CX + 150, CY - 44),
          (110, "stroma", CX + 150, CY - 12), (138, "granum (stack of thylakoids)", 331, tops[308][2]),
          (166, "thylakoid lumen", 322, tops[308][4]), (222, "stroma thylakoid", 266, 148)]
for y, s, x, yy in labels:
    fig.line(x, yy, 430, y - 5, INK, 1)
    fig.text(436, y, s, 14, anchor="start")
fig.line(120, 192, 98, 232, OCHRE, 1)
fig.text(90, 246, "starch grain", 14, OCHRE)
fig.line(212, 201, 236, 232, BLUE, 1)
fig.text(246, 246, "plastid DNA", 14, BLUE)

fig.line(20, 262, 640, 262, "#b9ae9c", 1)
fig.text(20, 288, "b  Plastid family: main conversions", 15, anchor="start", weight="bold")


def box(x, y, name, sub, color, fill):
    fig.rect(x - 62, y - 25, 124, 50, fill, color, 2, rx=10)
    fig.text(x, y - 4, name, 14, weight="bold")
    fig.text(x, y + 15, sub, 13)


box(84, 400, "proplastid", "small, simple", INK, "#efe9dc")
box(262, 336, "etioplast", "prolamellar body", OCHRE, "#f3e6c8")
box(430, 336, "chloroplast", "thylakoids", GREEN, "#e0ead2")
box(578, 336, "gerontoplast", "ageing leaf", INK, "#e8e2d6")
box(262, 464, "amyloplast", "starch", BLUE, "#dfe8ee")
box(430, 464, "chromoplast", "carotenoids", RED, "#eed9d1")
fig.arrow(120, 373, 197, 342)
fig.text(140, 346, "dark", 13)
fig.arrow(326, 336, 366, 336)
fig.text(346, 326, "light", 13)
fig.arrow(148, 396, 378, 364, GREEN)
fig.text(222, 404, "light", 13, GREEN)
fig.arrow(120, 427, 197, 458)
fig.arrow(312, 437, 390, 364, both=True)
fig.arrow(430, 363, 430, 437, both=True)
fig.arrow(326, 464, 366, 464)
fig.arrow(494, 336, 514, 336)
fig.text(440, 404, "e.g. ripening fruit", 13, anchor="start")
fig.save(__file__)
