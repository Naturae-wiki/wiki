"""Left: the staggered sandwich M(C5H5)2 projected from computed coordinates (Fe-C 204 pm, C-C 142 pm).
Right: occupation of the five frontier (mostly d) orbitals for 15 to 20 electrons.
Used by content/inorganic-chemistry/transition-metals-and-organometallics/metallocenes.md"""
import sys
from math import cos, pi, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 380)
MC, CC, TILT = 204, 142, 0.28              # pm, pm, rad (viewing tilt)
R = CC / (2 * sin(pi / 5))                 # radius of the ring
H = sqrt(MC ** 2 - R ** 2)                 # metal to ring centre
S, X0, Y0 = 0.62, 120, 185


def ring(z, phase):
    out = []
    for i in range(5):
        a = phase + 2 * pi * i / 5
        x, d = R * cos(a), R * sin(a)
        out.append((X0 + S * x, Y0 - S * (z * cos(TILT)) + S * d * sin(TILT) , d))
    return out


for z, phase, name in ((H, pi / 2, "upper"), (-H, -pi / 2, "lower")):
    p = ring(z, phase)
    for x, y, d in p:
        fig.line(X0, Y0, x, y, "#a89f8f", 1.1, "3 3")
    for i in range(5):
        a, b = p[i], p[(i + 1) % 5]
        front = a[2] + b[2] > 0
        fig.line(a[0], a[1], b[0], b[1], INK, 3.4 if front else 1.7)
    for x, y, d in p:
        fig.circle(x, y, 3.6, fill=INK, stroke=INK)
fig.circle(X0, Y0, 15, fill=RED, stroke=RED)
fig.text(X0, Y0 + 5, "Fe", 14, "#ffffff", weight="bold")
fig.text(X0, 26, "Ferrocene, staggered", 15, weight="bold")
fig.text(X0, 330, "each dot: C–H", 13)
fig.text(X0, 350, "Fe–ring centre: 164 pm", 13)
assert round(H) == 164

COLS = [("V", 15, (1, 1, 1), (0, 0)), ("Cr", 16, (2, 1, 1), (0, 0)), ("Fe^+", 17, (2, 1, 2), (0, 0)),
        ("Fe", 18, (2, 2, 2), (0, 0)), ("Co", 19, (2, 2, 2), (1, 0)), ("Ni", 20, (2, 2, 2), (1, 1))]


def level(x, y, n, up=0):
    fig.line(x - 9, y, x + 9, y, INK, 2.2)
    if n == 1:
        fig.arrow(x, y + 10, x, y - 13, BLUE, 1.5)
    elif n == 2:
        fig.arrow(x - 4, y + 10, x - 4, y - 13, BLUE, 1.5)
        fig.arrow(x + 4, y - 11, x + 4, y + 12, BLUE, 1.5)


fig.text(475, 26, "Electrons in the five frontier orbitals", 15, weight="bold")
fig.text(262, 105, "e_1^*", 15, RED)
fig.text(262, 212, "e_2, a_1", 15)
for k, (m, n, low, high) in enumerate(COLS):
    x = 318 + 62 * k
    for i, o in enumerate(high):
        level(x - 13 + 26 * i, 100, o)
    e2, a1 = low[:2], low[2]            # e2 pair side by side, a1 below (the order varies with the metal)
    for i, o in enumerate(e2):
        level(x - 13 + 26 * i, 192, o)
    level(x, 232, a1)
    unpaired = sum(1 for o in (*e2, a1, *high) if o == 1)
    assert sum(e2) + a1 + sum(high) + 12 == n
    fig.text(x, 280, m, 16, weight="bold")
    fig.text(x, 304, str(n), 15, RED if n != 18 else INK, weight="bold")
    fig.text(x, 328, str(unpaired), 15)
fig.text(286, 304, "total", 13, anchor="end")
fig.text(286, 328, "unpaired", 13, anchor="end")
fig.line(294, 146, 648, 146, RED, 1.5, "6 4")
fig.text(475, 140, "antibonding above this line", 13, RED)
fig.save(__file__)
