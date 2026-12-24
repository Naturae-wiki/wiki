"""Mechanism of electrophilic aromatic substitution through the arenium ion, and the places of its positive charge
when a substituted benzene is attacked ortho, meta or para to the group G.
Used by organic-chemistry/reaction-mechanisms/electrophilic-aromatic-substitution."""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 520)
R = 34


def at(cx, cy, i, r=R):
    a = -pi / 2 + i * pi / 3
    return cx + r * cos(a), cy + r * sin(a)


def ring(cx, cy, doubles):
    for i in range(6):
        fig.line(*at(cx, cy, i), *at(cx, cy, i + 1), width=1.8)
        if i in doubles:
            (x1, y1), (x2, y2) = at(cx, cy, i, R - 6), at(cx, cy, i + 1, R - 6)
            fig.line(x1 + 0.12 * (x2 - x1), y1 + 0.12 * (y2 - y1), x2 - 0.12 * (x2 - x1), y2 - 0.12 * (y2 - y1), width=1.8)


def sp3(cx, cy, i=0):
    """H and E on ring carbon i."""
    x, y = at(cx, cy, i)
    a = -pi / 2 + i * pi / 3
    ends = []
    for t, s in ((-0.6, "H"), (0.6, "E")):
        ux, uy = cos(a + t), sin(a + t)
        fig.line(x, y, x + 19 * ux, y + 19 * uy)
        ends.append((x + 28 * ux, y + 28 * uy))
        fig.text(ends[-1][0], ends[-1][1] + 5, s, 15, BLUE if s == "E" else INK, weight="bold" if s == "E" else None)
    return ends


# mechanism
fig.text(14, 24, "Mechanism", 14, anchor="start", weight="bold")
y = 110
ring(55, y, {0, 2, 4})
fig.text(116, y - 44, "E^+", 17, BLUE, weight="bold")
fig.curved(73, y - 25, 82, y - 60, 104, y - 51)
fig.arrow(115, y, 165, y)
fig.text(140, y + 20, "slow", 13)
for cx, dbl, plus in ((222, {2, 4}, 1), (334, {1, 4}, 3), (446, {1, 3}, 5)):
    ring(cx, y, dbl)
    ends = sp3(cx, y)
    px, py = at(cx, y, plus, R + 13)
    fig.text(px, py + 6, "+", 18, RED, weight="bold")
for x in (278, 390):
    fig.arrow(x - 13, y, x + 13, y, both=True)
fig.arrow(498, y, 548, y)
fig.text(523, y - 10, "− H^+", 13)
fig.text(523, y + 20, "fast", 13)
ring(598, y, {0, 2, 4})
fig.line(598, y - R, 598, y - R - 16)
fig.text(598, y - R - 21, "E", 15, BLUE, weight="bold")
fig.text(334, y + 76, "arenium ion: one cation, three resonance forms", 13, italic=True)
fig.line(14, 212, 646, 212, "#d0c7ba", 1)

# where the charge goes
fig.text(14, 238, "Where the charge goes when a group G is already on the ring", 14, anchor="start", weight="bold")
y = 345
for cx, k, name, l1, l2 in ((115, 1, "ortho attack", "charge on the carbon", "that carries G"),
                            (330, 2, "meta attack", "charge never on the", "carbon that carries G"),
                            (545, 3, "para attack", "charge on the carbon", "that carries G")):
    ring(cx, y, ())
    fig.path([at(cx, y, k + j, R - 7) for j in range(1, 6)], width=1.6, dash="4 4")
    fig.line(cx, y - R, cx, y - R - 16)
    fig.text(cx, y - R - 21, "G", 15, weight="bold")
    sp3(cx, y, k)
    for j in (1, 3, 5):
        i = (k + j) % 6
        px, py = at(cx, y, i, R + 21)
        if i == 0:
            px, py = cx - 26, y - R - 3
        fig.text(px, py + 5, "+⅓", 14, RED, weight="bold")
    fig.text(cx, y + 92, name, 14, weight="bold")
    fig.text(cx, y + 112, l1, 13)
    fig.text(cx, y + 129, l2, 13)
fig.text(330, 506, "Dashed line: four π electrons spread over five carbons. Each charge is the Hückel value.", 13, italic=True)
fig.save(__file__)
