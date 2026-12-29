"""Water vascular system of a sea star (schematic plan) and a tube foot before and after its ampulla
contracts, drawn to scale from conservation of volume: ampulla radius 1.0 to 0.8 mm, foot radius 0.4 mm.
Used by content/zoology/animal-diversity/echinoderms.md
"""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 370, 13)
cx, cy = 165, 195
P = lambda r, deg: (cx + r * cos(deg * pi / 180), cy + r * sin(deg * pi / 180))
fig.text(165, 22, "Sea star, seen through from above", 14, weight="bold")
pts = []
for k in range(5):
    a = -90 + 72 * k
    pts += [P(105, a - 13), P(146, a - 5), P(152, a), P(146, a + 5), P(105, a + 13), P(57, a + 36)]
fig.path(pts, INK, 1.8, fill="#f1e6d2", close=True)
for k in range(5):
    a = -90 + 72 * k
    fig.line(*P(26, a), *P(138, a), BLUE, 2.4)
    ux, uy = -sin(a * pi / 180), cos(a * pi / 180)
    for r in range(44, 132, 19):
        x, y = P(r, a)
        fig.line(x - 8 * ux, y - 8 * uy, x + 8 * ux, y + 8 * uy, BLUE, 1.2)
        for s in (-1, 1):
            fig.circle(x + 10 * s * ux, y + 10 * s * uy, 2.6, fill="#c9d8e4", stroke=BLUE, width=1)
fig.circle(cx, cy, 26, stroke=BLUE, width=3)
fig.circle(cx, cy, 7, fill=INK)
mx, my = P(46, -54)
fig.line(*P(27, -54), mx, my, RED, 3)
fig.circle(mx, my, 6, fill=RED, stroke=RED)


def lab(x, y, s, tx, ty, anchor="start", color=INK):
    fig.line(x, y, tx, ty, color, 1)
    fig.text(tx + (4 if anchor == "start" else -4), ty + 4, s, color=color, anchor=anchor)


lab(mx, my, "madreporite, with", 222, 86, color=RED)
fig.text(226, 107, "the stone canal", color=RED, anchor="start")
lab(*P(26, 162), "ring canal", 74, 240, "end", BLUE)
fig.line(cx, cy, cx, 338)
fig.text(cx, 354, "mouth, on the lower side")
x, y = P(112, -90)
lab(x, y, "radial canal", 110, 62, "end", BLUE)
x, y = P(82, -90)
lab(x - 10, y, "tube feet", 110, 96, "end", BLUE)

M = 22
V = 4 / 3 * pi * (1 - 0.8 ** 3)
ext = V / (pi * 0.4 ** 2)
fig.text(505, 22, "One tube foot, in section", 14, weight="bold")
wall = 118
fig.rect(362, wall, 285, 14, fill="#e3cfa6", stroke=INK, width=1)
fig.text(507, wall + 11.5, "body wall")
for x, r, L, t in ((420, 1.0, 3.0, "relaxed"), (580, 0.8, 3.0 + ext, "contracted")):
    w = 0.4 * M
    bot = wall + 14 + L * M
    fig.rect(x - w, wall - 6, 2 * w, bot - wall + 6, fill="#c9d8e4", stroke=BLUE, width=1.6)
    fig.circle(x, wall - r * M, r * M, fill="#c9d8e4", stroke=BLUE, width=1.6)
    fig.line(x - 13, bot, x + 13, bot, INK, 4)
    fig.text(x, 58, "ampulla " + t)
    fig.line(x + 20, wall + 14, x + 20, bot, INK, 1)
    fig.line(x + 16, wall + 14, x + 24, wall + 14, INK, 1)
    fig.line(x + 16, bot, x + 24, bot, INK, 1)
    fig.text(x + 26, (wall + 14 + bot) / 2 + 4, "%.1f mm" % L, anchor="start")
fig.arrow(456, 95, 546, 95, INK)
fig.text(420, 218, "adhesive disc")
fig.text(505, 330, "Volume pushed out of the ampulla: %.1f mm^3" % V)
fig.text(505, 350, "= foot cross-section × %.1f mm" % ext)
fig.save(__file__)
