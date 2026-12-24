"""Schematic HSQC and HMBC map of ethyl ethanoate: one-bond and two- or three-bond C-H correlations.

Used by: analytical-chemistry/spectroscopic-analysis/carbon-13-and-two-dimensional-nmr
"""
import sys
from math import cos, exp, pi, radians, comb
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 470, font=13)
# structure with atom letters a (acyl CH3), b (C=O), c (OCH2), d (CH3)
ATOMS = [("CH_3", 3.46, 0), ("", 2.6, 0.5), ("O", 1.73, 0), ("C", 0.87, 0.5), ("<H_3C", 0, 0), ("O", 0.87, 1.5)]
BONDS = [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (3, 5, 2)]
pos = fig.molecule(ATOMS, BONDS, x=548, y=120, scale=40)
for i, (s, dx, dy) in {0: ("d", 4, 24), 1: ("c (CH_2)", 4, -10), 3: ("b", 0, 26), 4: ("a", 0, 24)}.items():
    fig.text(pos[i][0] + dx, pos[i][1] + dy, s, color=RED, weight="bold")

C = {"a": 21.0, "b": 171.4, "c": 60.5, "d": 14.2}   # 13C shifts / ppm
H = {"a": 2.05, "c": 4.12, "d": 1.26}                # 1H shifts / ppm
HSQC = [(k, k) for k in H]
HMBC = [("a", "b"), ("c", "b"), ("c", "d"), ("d", "c")]   # (proton, carbon), two or three bonds apart
X, Y = lambda d: 80 + (5 - d) / 5 * 340, lambda d: 75 + d / 180 * 325
fig.rect(80, 75, 340, 325)
for k, d in H.items():
    fig.line(X(d), 75, X(d), 400, color="#b9b2a6", width=1, dash="2 4")
    fig.line(X(d), 73, X(d), 48, width=2.4)
    fig.text(X(d), 42, "H " + k, color=RED)
for k, d in C.items():
    fig.line(80, Y(d), 420, Y(d), color="#b9b2a6", width=1, dash="2 4")
    fig.line(422, Y(d), 440, Y(d), width=2.4)
    dy = {"a": 13, "d": -3}.get(k, 5)
    fig.text(446, Y(d) + dy, "C " + k, color=RED, anchor="start")
for h, c in HSQC:
    fig.circle(X(H[h]), Y(C[c]), 6, fill=BLUE, stroke=BLUE)
for h, c in HMBC:
    fig.rect(X(H[h]) - 6, Y(C[c]) - 6, 12, 12, stroke=OCHRE, width=2.4)
for t in range(0, 6):
    fig.line(X(t), 400, X(t), 406)
    fig.text(X(t), 422, str(t))
for t in range(0, 181, 60):
    fig.line(74, Y(t), 80, Y(t))
    fig.text(70, Y(t) + 5, str(t), anchor="end")
fig.text(250, 446, "^1H shift / ppm")
fig.text(14, 62, "^{13}C shift / ppm", anchor="start")
fig.circle(480, 262, 6, fill=BLUE, stroke=BLUE)
fig.text(496, 267, "HSQC: one bond", anchor="start")
fig.rect(474, 292, 12, 12, stroke=OCHRE, width=2.4)
fig.text(496, 303, "HMBC: two or", anchor="start")
fig.text(496, 321, "three bonds", anchor="start")
fig.save(__file__)
