"""Left: an eight-ring window of a zeolite and four molecules, all to the same scale.
Centre: one cage of MOF-5 as nodes and linkers. Right: gas delivered by an adsorbent emptied
from 65 to 5 bar, against the adsorption constant (Langmuir model).
Used by content/inorganic-chemistry/solid-state-chemistry/zeolites-and-metal-organic-frameworks.md"""
import sys
from math import cos, log10, pi, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE, PAPER

fig = Svg(660, 370)

# window: 8 oxygens (radius 135 pm) around a free opening of 410 pm; 8 Si or Al outside, 161 pm from O
S = 0.142                                              # px per pm
cx, cy, ro = 105, 125, 410 / 2 + 135
c = cos(pi / 8)
rt = ro * c + sqrt(161 ** 2 - (ro * sin(pi / 8)) ** 2)
fig.text(105, 24, "zeolite A, 8-ring window", 14, weight="bold")
pts = []
for k in range(8):
    a, b = k * pi / 4 + pi / 8, (k + 0.5) * pi / 4 + pi / 8
    pts += [(cx + S * ro * cos(a), cy + S * ro * sin(a)), (cx + S * rt * cos(b), cy + S * rt * sin(b))]
fig.path(pts, INK, 2, close=True)
for i, (x, y) in enumerate(pts):
    if i % 2 == 0:
        fig.circle(x, y, S * 135, stroke=RED, width=1.2)
    else:
        fig.circle(x, y, 4, fill=INK)
fig.circle(cx, cy, S * 205, stroke=BLUE, width=1.6)
fig.text(cx, cy + 5, "0.41 nm", 13, BLUE)
fig.text(105, 224, "same scale (diameter in nm):", 13)
for x, d, name in ((22, 265, "H_2O"), (71, 364, "N_2"), (133, 430, "butane"), (204, 500, "isobutane")):
    fig.circle(x, 278, S * d / 2, fill="#e3dccd")
    fig.text(x, 282, f"{d / 1000:.2f}", 13)
    fig.text(x, 338, name, 13)
fig.line(4, 322, 162, 322, GREEN, 2)
fig.text(83, 358, "enter", 13, GREEN)
fig.line(172, 322, 236, 322, RED, 2, "4 4")
fig.text(204, 358, "kept out", 13, RED)

# MOF-5 cage: Zn4O nodes at the corners, a linker along each edge
fig.text(335, 24, "MOF-5, one cage", 14, weight="bold")
E = 112
P = lambda p: (262 + E * (p[0] + 0.36 * p[1]), 218 - E * (p[2] + 0.3 * p[1]))
C = [(i, j, k) for j in (1, 0) for i in (0, 1) for k in (0, 1)]
for m, p in enumerate(C):
    for q in C[m + 1:]:
        if sum(a != b for a, b in zip(p, q)) == 1:
            (x1, y1), (x2, y2) = P(p), P(q)
            back = (0, 1, 0) in (p, q)
            fig.line(x1, y1, x2, y2, INK, 1 if back else 1.6, "3 3" if back else None)
            u, v = (x2 - x1), (y2 - y1)
            fig.line(x1 + .3 * u, y1 + .3 * v, x2 - .3 * u, y2 - .3 * v, OCHRE, 7)
for p in C:
    fig.circle(*P(p), 8, fill=BLUE, stroke=INK)
gx, gy = P((.5, .5, .5))
fig.circle(gx, gy, 27, fill="none", stroke=GREEN, width=1.4)
fig.text(gx, gy + 5, "pore", 13, GREEN)
fig.circle(262, 262, 7, fill=BLUE)
fig.text(276, 267, "node, Zn_4O", 13, anchor="start")
fig.line(252, 288, 270, 288, OCHRE, 7)
fig.text(280, 293, "linker, bdc^{2−}", 13, anchor="start")
fig.text(335, 322, "node to node 1.29 nm", 13)
fig.text(335, 342, "density 0.60 g/cm^3", 13)

# working capacity
p1, p2 = 5, 65
W = lambda K: K * p2 / (1 + K * p2) - K * p1 / (1 + K * p1)
X = lambda K: 478 + 42 * (log10(K) + 3)
Y = lambda w: 300 - 380 * w
fig.text(562, 24, "gas delivered, 65 to 5 bar", 14, weight="bold")
fig.line(478, Y(0), 652, Y(0))
fig.line(478, Y(0), 478, Y(0.65))
for w in (0, .2, .4, .6):
    fig.line(474, Y(w), 478, Y(w), width=1.2)
    fig.text(470, Y(w) + 4.5, f"{w:g}", 13, anchor="end")
for e, lab in ((-3, "0.001"), (-1, "0.1"), (1, "10")):
    fig.line(X(10 ** e), Y(0), X(10 ** e), Y(0) + 4, width=1.2)
    fig.text(X(10 ** e), Y(0) + 18, lab, 13)
fig.path([(X(10 ** (-3 + 4 * k / 70)), Y(W(10 ** (-3 + 4 * k / 70)))) for k in range(71)], INK, 2.2)
K0 = 1 / sqrt(p1 * p2)
fig.line(X(K0), Y(0), X(K0), Y(W(K0)), RED, 1.2, "3 3")
fig.circle(X(K0), Y(W(K0)), 4, fill=RED, stroke=RED)
fig.text(X(K0), Y(W(K0)) - 10, "0.57 at K = 0.055", 13, RED)
fig.text(486, 60, "fraction of full capacity", 13, anchor="start")
fig.text(482, 288, "weak", 13, anchor="start")
fig.text(652, 190, "strong", 13, anchor="end")
fig.text(562, 338, "K in bar^{−1} (log scale)", 13)
fig.save(__file__)
