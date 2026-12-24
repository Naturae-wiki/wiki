"""Hybrid orbitals: angular shape of an sp hybrid, directions of the sp, sp2 and sp3 sets, the angle between two
equivalent hybrids as a function of their s character (cos angle = -s/(1-s)), and the pi bond of ethene.

Angular functions: s = 1, p = sqrt(3) cos(theta), common factor 1/sqrt(4 pi) left out.
Used by content/general-chemistry/chemical-bonding/valence-bond-theory-and-hybridisation.md
"""
import sys
from math import acos, cos, degrees, pi, radians, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import BLUE, GREEN, INK, RED, Svg

fig = Svg(660, 470)
S = 34  # pixels per unit of the angular function


def lobe(x, y, direction, s_part, start, stop, color, dash=None, fill="none", n=36, width=1.8, scale=S):
    """Polar plot of |sqrt(s) + sqrt(1 - s) sqrt(3) cos t| for t between start and stop, in degrees."""
    pts = []
    for k in range(n + 1):
        t = radians(start + (stop - start) * k / n)
        r = scale * abs(sqrt(s_part) + sqrt(1 - s_part) * sqrt(3) * cos(t))
        a = radians(direction) + t
        pts.append((x + r * cos(a), y - r * sin(a)))
    fig.path(pts, color, width, dash, fill, close=True)


def node(s_part):
    """Angle from the axis at which the hybrid changes sign."""
    return degrees(acos(-sqrt(s_part) / (sqrt(1 - s_part) * sqrt(3))))


y = 112
for x, title in ((78, "One sp hybrid"), (238, "sp set: 180°"), (404, "sp^2 set: 120°"), (572, "sp^3 set: 109.5°")):
    fig.text(x, 24, title, 14, weight="bold")
n = node(0.5)
lobe(70, y, 0, 0.5, -n, n, BLUE, fill="#dfe7ec")
lobe(70, y, 0, 0.5, n, 360 - n, RED, fill="#f1e0dc", n=16)
fig.text(100, y + 5, "+", 16)
fig.text(59, y + 5, "−", 13)
fig.text(78, 176, "s and p add on the right,", 13)
fig.text(78, 193, "cancel on the left", 13)
SETS = [(238, 0.5, [0, 180]), (404, 1 / 3, [90, 210, 330]), (572, 0.25, [90 + 54.74, 90 - 54.74])]
for x, s, directions in SETS:
    n = node(s)
    cy = y + 10 if len(directions) == 3 else y
    for d in directions:
        lobe(x, cy, d, s, -n, n, BLUE, scale=26, n=20, width=1.4)
    for d in directions:
        fig.arrow(x, cy, x + 66 * cos(radians(d)), cy - 66 * sin(radians(d)), INK, 2)
    fig.circle(x, cy, 3, fill=INK)
fig.text(238, 176, "back lobes left out;", 13)
fig.text(238, 193, "two p orbitals remain", 13)
fig.text(404, 193, "one p orbital remains", 13)
fig.text(572, 144, "two of the four; the others", 13)
fig.text(572, 163, "point down, in front of", 13)
fig.text(572, 180, "and behind the page", 13)
fig.line(10, 210, 650, 210, INK, 0.8)

X = lambda s: 62 + 5.4 * s
Y = lambda a: 420 - (a - 90) * 1.9
fig.line(X(0), Y(90), X(53), Y(90))
fig.line(X(0), Y(90), X(0), Y(184))
for s in (0, 10, 20, 30, 40, 50):
    fig.line(X(s), Y(90), X(s), Y(90) + 5)
    fig.text(X(s), Y(90) + 19, str(s), 13)
for a in (90, 120, 150, 180):
    fig.line(X(0) - 5, Y(a), X(0), Y(a))
    fig.text(X(0) - 9, Y(a) + 5, f"{a}°", 13, anchor="end")
fig.text(X(26), 458, "s character of the two hybrids / %", 13)
fig.text(X(1), 234, "angle between them", 13, anchor="start")
fig.path([(X(s), Y(degrees(acos(-(s / 100) / (1 - s / 100))))) for s in [k * 1.0 for k in range(50)] + [49.8, 50]], GREEN, 2.2)
for s, label in ((25, "sp^3"), (100 / 3, "sp^2"), (50, "sp")):
    a = degrees(acos(-(s / 100) / (1 - s / 100)))
    fig.circle(X(s), Y(a), 4, fill=INK)
    fig.text(X(s) - 9, Y(a) - 11, label, 14, anchor="end", weight="bold")
for angle, label, dx, dy, anchor in ((104.5, "H_2O", -7, -6, "end"), (107.3, "NH_3", 9, 13, "start"), (92.1, "H_2S", 0, -11, "middle")):
    c = -cos(radians(angle))
    s = 100 * c / (1 + c)
    fig.circle(X(s), Y(angle), 4, fill="#fbf8f2", stroke=RED, width=2)
    fig.text(X(s) + dx, Y(angle) + dy, label, 13, RED, anchor)

fig.text(505, 234, "Ethene: one σ and one π bond", 14, weight="bold")
c1, c2, cy = 458, 552, 340
for x in (c1, c2):
    for up in (1, -1):
        lobe(x, cy, 90 * up, 0, -90, 90, RED if up == 1 else BLUE, fill="#f1e0dc" if up == 1 else "#dfe7ec", n=18, width=1.5, scale=28)
fig.line(c1, cy, c2, cy, INK, 2.2)
for sy in (-27, 27):
    fig.line(c1 + 28, cy + sy, c2 - 28, cy + sy, INK, 1.4, "3 3")
for x, d in ((c1, -1), (c2, 1)):
    fig.path([(x, cy), (x + d * 40, cy + 26), (x + d * 46, cy + 18)], width=0.5, fill=INK, close=True)
    seg = ""
    for k in range(1, 8):
        t = k / 7
        px, py = x + d * 43 * t, cy - 22 * t
        seg += f"M{px - d * 1.8 * t:.1f},{py - 3.6 * t:.1f}L{px + d * 1.8 * t:.1f},{py + 3.6 * t:.1f}"
    fig.raw(f'<path d="{seg}" stroke="{INK}" stroke-width="1.4"/>')
    fig.text(x + d * 54, cy + 32, "H", 15)
    fig.text(x + d * 54, cy - 20, "H", 15)
fig.text(505, cy - 8, "σ", 15)
fig.text(505, cy - 34, "π", 15)
fig.text(505, cy + 44, "π", 15)
fig.text(505, 438, "the two p orbitals overlap side by side,", 13)
fig.text(505, 455, "above and below the plane of the atoms", 13)
fig.save(__file__)
