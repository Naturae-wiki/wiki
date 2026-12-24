"""Left: d levels of a nine-electron ion in a regular octahedron and in one elongated along z (not to scale).
Right: energy of the two electronic states against the distortion Q in the linear model, with K = 70 N/m (assumed)
and the minimum at the Q found from measured Cu-O distances of hexaaquacopper(II) (198.1 and 233.2 pm).
Used by content/inorganic-chemistry/coordination-chemistry/jahn-teller-effect.md"""
import sys
from math import sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

fig = Svg(660, 420, font=13)


def level(x, y, n, color, w=28):
    fig.line(x - w / 2, y, x + w / 2, y, color, 2.6)
    fig.arrow(x - (5 if n == 2 else 0), y + 13, x - (5 if n == 2 else 0), y - 14, INK, 1.4)
    if n == 2:
        fig.arrow(x + 5, y - 14, x + 5, y + 13, INK, 1.4)


fig.text(66, 22, "octahedron", 14, weight="bold")
fig.text(212, 22, "elongated along z", 14, weight="bold")
level(46, 128, 2, RED)
level(82, 128, 1, RED)
fig.text(64, 162, "e_g", 14, RED)
for x in (30, 64, 98):
    level(x, 312, 2, GREEN)
fig.text(64, 346, "t_{2g}", 14, GREEN)
level(196, 84, 1, RED)
fig.text(220, 89, "x^2 − y^2", 14, RED, "start")
level(196, 172, 2, RED)
fig.text(220, 177, "z^2", 14, RED, "start")
level(196, 292, 2, GREEN)
fig.text(220, 297, "xy", 14, GREEN, "start")
level(180, 338, 2, GREEN)
level(214, 338, 2, GREEN)
fig.text(236, 343, "xz, yz", 14, GREEN, "start")
for a, b in ((128, 84), (128, 172)):
    fig.line(100, a, 178, b, INK, 0.9, "3 3")
for b, x in ((292, 178), (338, 162)):
    fig.line(116, 312, x, b, INK, 0.9, "3 3")
fig.arrow(286, 84, 286, 172, INK, 1.3, both=True)
fig.text(279, 133, "δ", 15, anchor="end")
fig.text(150, 392, "levels not to scale", 13)
fig.line(306, 14, 306, 408, INK, 1)

AX, EQ, K, NA = 233.2, 198.1, 70.0, 6.02214e23
q = (AX - EQ) / 3
Q0 = sqrt(12) * q                                   # pm
kj = lambda Q, s: (0.5 * K * Q * Q + s * K * Q0 * Q) * 1e-24 * NA / 1000
X = lambda Q: 496 + 1.62 * Q
Y = lambda e: 284 - 1.32 * e
fig.text(484, 22, "energy of the two states / (kJ/mol)", 14, weight="bold")
fig.line(X(-80), Y(-70), X(-80), Y(168))
fig.line(X(-80), Y(-70), X(82), Y(-70))
for e in (0, 50, 100, 150):
    fig.line(X(-80) - 5, Y(e), X(-80), Y(e))
    fig.text(X(-80) - 8, Y(e) + 5, str(e), 13, anchor="end")
for Q in (-40, 0, 40):
    fig.line(X(Q), Y(-70), X(Q), Y(-70) + 5)
    fig.text(X(Q), Y(-70) + 20, str(Q).replace("-", "−"), 13)
fig.text(X(0), 412, "distortion Q / pm", 13)
fig.line(X(-80), Y(0), X(82), Y(0), INK, 0.9, "3 4")
for s, c, d in ((-1, BLUE, None), (1, RED, "7 5")):
    pts = [(X(Q), Y(kj(Q, s))) for Q in range(-80, 81, 4) if kj(Q, s) <= 165]
    fig.path(pts, c, 2.3, d)
e0, gap = -kj(Q0, -1), kj(Q0, 1) - kj(Q0, -1)
fig.arrow(X(Q0), Y(-e0) - 2, X(Q0), Y(kj(Q0, 1)) + 2, INK, 1.5)
fig.text(X(Q0) + 7, Y(48), f"{gap:.0f}", 14, anchor="start")
fig.arrow(X(0), Y(0), X(0), Y(-e0), INK, 1.3, both=True)
fig.text(X(0) + 7, Y(-e0) + 9, f"{e0:.0f}", 14, anchor="start")
fig.text(X(56), Y(-60), "long axis", 13)
fig.text(X(-54), Y(-60), "short axis", 13)
fig.save(__file__)
print(Q0, e0, gap)
