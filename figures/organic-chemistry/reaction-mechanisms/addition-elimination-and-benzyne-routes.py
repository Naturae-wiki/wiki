"""Two routes of nucleophilic aromatic substitution: addition-elimination on 1-fluoro-4-nitrobenzene, and the benzyne
route from chlorobenzene labelled at the carbon that bears chlorine.
Used by organic-chemistry/reaction-mechanisms/nucleophilic-aromatic-substitution."""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 520)
R = 32


def at(cx, cy, i, r=R):
    a = -pi / 2 + i * pi / 3
    return cx + r * cos(a), cy + r * sin(a)


def inner(cx, cy, i, r):
    (x1, y1), (x2, y2) = at(cx, cy, i, r), at(cx, cy, i + 1, r)
    fig.line(x1 + 0.12 * (x2 - x1), y1 + 0.12 * (y2 - y1), x2 - 0.12 * (x2 - x1), y2 - 0.12 * (y2 - y1), width=1.8)


def ring(cx, cy, doubles, triple=None):
    for i in range(6):
        fig.line(*at(cx, cy, i), *at(cx, cy, i + 1), width=1.8)
        if i in doubles or i == triple:
            inner(cx, cy, i, R - 6)
        if i == triple:
            inner(cx, cy, i, R + 6)


def top(cx, cy, s, color=INK):
    fig.line(cx, cy - R, cx, cy - R - 16)
    fig.text(cx - 5.5, cy - R - 21, s, 15, color, anchor="start")


def nitro(cx, cy, quinoid=False):
    """NO2 below ring atom 3; quinoid: C=N and two O minus."""
    y = cy + R
    if quinoid:
        for s in (-2.5, 2.5):
            fig.line(cx + s, y, cx + s, y + 14, width=1.7)
    else:
        fig.line(cx, y, cx, y + 14, width=1.7)
    ny = y + 24
    fig.text(cx - 5.5, ny + 5, "N^+", 15, anchor="start")
    for s, lab, dbl in ((-1, "O", not quinoid), (1, "O^−", False)):
        x1, y1, x2, y2 = cx + s * 8, ny + 6, cx + s * 20, ny + 15
        if dbl:
            for o in (-2, 2):
                fig.line(x1 + 0.6 * o, y1 + 0.8 * o, x2 + 0.6 * o, y2 + 0.8 * o, width=1.7)
        else:
            fig.line(x1, y1, x2, y2, width=1.7)
        if s < 0:
            fig.text(cx - 27, ny + 26, "O", 15)
            if quinoid:
                fig.text(cx - 38, ny + 18, "−", 13)
        else:
            fig.text(cx + 21, ny + 26, lab, 15, anchor="start")


def sp3(cx, cy, a, b):
    x, y = at(cx, cy, 0)
    for s, lab, c in ((-1, a, BLUE), (1, b, INK)):
        fig.line(x, y, x + s * 11, y - 16)
        fig.text(x + s * 15, y - 21, lab, 15, c)


# addition-elimination
fig.text(14, 24, "Addition, then elimination", 14, anchor="start", weight="bold")
y = 118
ring(90, y, {1, 3, 5})
top(90, y, "F")
nitro(90, y)
fig.text(34, y - 42, "Nu^−", 16, BLUE)
fig.curved(52, y - 50, 70, y - 60, 85, y - R - 3)
fig.curved(76, y - 27, 50, y - 34, 58, y - 3)
fig.curved(73, y + 27, 62, y + 46, 86, y + 37)
fig.arrow(150, y, 200, y)
fig.text(175, y + 20, "slow", 13)
for cx, dbl, q in ((262, {1, 4}, False), (398, {1, 4}, True)):
    ring(cx, y, dbl)
    sp3(cx, y, "Nu", "F")
    nitro(cx, y, q)
fig.text(280, y + R + 10, "−", 18, RED, weight="bold")
fig.arrow(312, y, 348, y, both=True)
fig.arrow(460, y, 510, y)
fig.text(485, y - 10, "− F^−", 13)
fig.text(485, y + 20, "fast", 13)
ring(580, y, {1, 3, 5})
top(580, y, "Nu", BLUE)
nitro(580, y)
fig.text(330, y + 118, "Meisenheimer complex, two of its resonance forms", 13, italic=True)
fig.line(14, 256, 646, 256, "#d0c7ba", 1)

# benzyne
fig.text(14, 282, "Elimination, then addition (benzyne)", 14, anchor="start", weight="bold")


def star(cx, cy):
    fig.circle(*at(cx, cy, 0), 4.5, RED, RED, 0.5)


y = 390
ring(80, y, {0, 2, 4})
top(80, y, "Cl")
x, yy = at(80, y, 1)
fig.line(x, yy, x + 14, yy - 8)
fig.text(x + 22, yy - 8, "H", 15)
star(80, y)
fig.arrow(145, y, 225, y)
fig.text(185, y - 10, "strong base", 13)
fig.text(185, y + 20, "− HCl", 13)
ring(290, y, {2, 4}, 0)
star(290, y)
fig.text(290, y + 62, "benzyne", 14, weight="bold")
for yy, c, lab in ((y - 34, 0, "attack on the labelled carbon"), (y + 72, 1, "attack on its neighbour")):
    fig.arrow(345, y + (-6 if c == 0 else 8), 440, yy)
    ring(500, yy, {1, 3, 5})
    star(500, yy)
    if c == 0:
        top(500, yy, "Nu", BLUE)
    else:
        px, py = at(500, yy, 1)
        fig.line(px, py, px + 14, py - 8)
        fig.text(px + 17, py - 6, "Nu", 15, BLUE, anchor="start")
    fig.text(598, yy + 5, "50 %", 15, weight="bold")
fig.circle(24, 494, 4.5, RED, RED, 0.5)
fig.text(36, 499, "carbon that carried chlorine, marked with ^{14}C", 13, anchor="start")
fig.save(__file__)
