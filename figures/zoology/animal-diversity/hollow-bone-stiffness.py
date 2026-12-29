"""Bending stiffness and strength of a tube compared with a solid rod of the same mass, length and material.

Used by content/zoology/animal-diversity/birds.md
"""
import sys
from math import pi, sqrt, cos, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 340, font=14)
X0, X1, Y0, Y1 = 62, 410, 288, 24
stiff = lambda k: (1 + k * k) / (1 - k * k)
strong = lambda k: (1 + k * k) / sqrt(1 - k * k)
px = lambda k: X0 + (X1 - X0) * k
py = lambda v: Y0 - (Y0 - Y1) * v / 10
for v in range(0, 11, 2):
    fig.line(X0, py(v), X1, py(v), "#ddd5c7" if v else INK, 1)
    fig.text(X0 - 8, py(v) + 5, str(v), 13, anchor="end")
fig.line(X0, Y0, X0, Y1)
for i in range(0, 6):
    fig.line(px(i / 5), Y0, px(i / 5), Y0 + 5)
    fig.text(px(i / 5), Y0 + 20, f"{i / 5:.1f}", 13)
fig.text((X0 + X1) / 2, 330, "inner radius / outer radius, k", 14)
fig.text(X0 + 8, 18, "value relative to a solid rod", 14, anchor="start")
ks = [0.9 * i / 70 for i in range(71)]
fig.path([(px(k), py(stiff(k))) for k in ks], BLUE, 2.6)
fig.path([(px(k), py(strong(k))) for k in ks], RED, 2.6, "7 4")
for f, c in ((stiff, BLUE), (strong, RED)):
    fig.circle(px(0.8), py(f(0.8)), 4.5, fill=c, stroke=c)
fig.text(px(0.8) - 10, py(stiff(0.8)) - 8, "stiffness 4.6", 14, BLUE, anchor="end")
fig.text(px(0.8) + 9, py(strong(0.8)) + 20, "strength 2.7", 14, RED, anchor="start")
fig.text(540, 40, "Same mass, same length", 14, weight="bold")
A = 26 * 26                                     # equal cross-section area, in units of pi
for k, y in ((0.0, 90), (0.6, 170), (0.8, 266)):
    R = sqrt(A / (1 - k * k)) * 0.95
    fig.circle(500, y, R, fill="#D9CDB6", width=1.8)
    if k:
        fig.circle(500, y, k * R, fill="#fbf8f2", width=1.8)
    fig.text(556, y + 5, f"k = {k:.1f}" if k else "solid, k = 0", 14, anchor="start")
fig.save(__file__)
