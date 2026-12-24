"""Anchoring junctions as chains of three modules (left) and a computed adhesion cluster (right).

Left: adherens junction and desmosome between two cells, integrin adhesion to the matrix; schematic.
Right: Bell-type cluster of N bonds sharing a force F. With x the closed fraction and f = F/(N f_b),
the steady state x exp(f/x) = g (1 - x) gives f = x ln(g (1 - x)/x); its maximum is f_c = u, u e^u = g/e.
Curves for g = k_on/k_0 = 10 and 2 (illustrative values).
Used by content/cell-biology/cells-in-tissues/cell-adhesion-and-junctions.md.
"""
import sys
from math import e, exp, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 400, font=13)
fig.text(170, 22, "The chain through a junction", weight="bold")
ML, MR = 140, 200                       # the two membranes
fig.rect(20, 34, ML - 20, 214, fill="#e9eff3", stroke="none")
fig.rect(MR, 34, 320 - MR, 214, fill="#e9eff3", stroke="none")
for x in (ML, MR):
    fig.line(x, 34, x, 248, width=3)
fig.text(26, 50, "cell 1", anchor="start")
fig.text(314, 50, "cell 2", anchor="end")


def side(y, s, col, wavy):
    """Cytoskeleton, adaptor and receptor on one side; s = -1 left, 1 right."""
    m = ML if s < 0 else MR
    fig.line(m + 22 * s, y, 170 + 3 * s, y, col, 4)
    fig.rect(min(m + 22 * s, m + 46 * s), y - 13, 24, 26, fill="#ffffff", stroke=col, width=2, rx=4)
    for d in (-9, 0, 9):
        pts = [(m + (46 + 6 * k) * s, y + d + (3 if wavy and k % 2 else 0)) for k in range(11)]
        fig.path(pts, col, 1.8)


for y, col, wavy, a, b in ((88, GREEN, False, "adherens junction", "cadherins; catenins; actin"),
                           (176, OCHRE, True, "desmosome", "cadherins; desmoplakin; keratin")):
    side(y, -1, col, wavy)
    side(y, 1, col, wavy)
    fig.rect(66, y + 19, 208, 36, fill="#ffffff", stroke=col, width=1, rx=5)
    fig.text(170, y + 33, a, color=col, weight="bold")
    fig.text(170, y + 49, b)
# integrin adhesion on the matrix
fig.rect(20, 282, 300, 60, fill="#e9eff3", stroke="none")
fig.line(20, 342, 320, 342, width=3)
fig.line(20, 370, 320, 370, OCHRE, 6)
for x in (60, 74, 88):
    fig.line(x, 326, x, 367, BLUE, 4)
fig.rect(50, 306, 48, 20, fill="#ffffff", stroke=BLUE, width=2, rx=4)
for d in (0, 7, 14):
    fig.line(98, 309 + d, 124, 309 + d, BLUE, 1.8)
fig.text(134, 302, "integrin adhesion", color=BLUE, anchor="start", weight="bold")
fig.text(134, 320, "talin; then actin", anchor="start")
fig.text(134, 361, "integrins", anchor="start")
fig.text(170, 391, "extracellular matrix")

# right: closed fraction against force per bond
X0, X1, Y0, Y1, FM = 400, 640, 330, 60, 1.4
px = lambda f: X0 + (X1 - X0) * f / FM
py = lambda x: Y0 + (Y1 - Y0) * x
fig.text(520, 22, "A cluster under load", weight="bold")
fig.text(362, 44, "fraction of bonds closed", anchor="start")
fig.line(X0, Y0, X0, Y1)
fig.line(X0, Y0, X1, Y0)
for v in (0, 0.5, 1):
    fig.line(X0 - 5, py(v), X0, py(v))
    fig.text(X0 - 9, py(v) + 4, f"{v:g}", anchor="end")
for v in (0, 0.5, 1):
    fig.line(px(v), Y0, px(v), Y0 + 5)
    fig.text(px(v), Y0 + 19, f"{v:g}")
fig.text(520, Y0 + 40, "force per bond, F / (N f_b)")
for g, col in ((10, RED), (2, BLUE)):
    u = 1.0
    for _ in range(50):                 # Newton for u e^u = g/e
        u -= (u * exp(u) - g / e) / (exp(u) * (1 + u))
    xc, x0 = u / (1 + u), g / (1 + g)
    pt = lambda x: (px(x * log(g * (1 - x) / x)), py(x))
    fig.path([pt(x0 + (xc - x0) * k / 60) for k in range(61)], col, 2.6)
    fig.path([pt(xc * (1 - k / 50) + 0.001) for k in range(51)], col, 1.6, dash="4 4")
    fig.circle(px(u), py(xc), 5, fill=col, stroke=col)
fig.text(px(0.62), py(0.86), "rebinding ratio 10", color=RED, anchor="start")
fig.text(px(0.5), py(0.42), "ratio 2", color=BLUE, anchor="start")
fig.text(px(1.4), py(0.1), "dot: cluster tears", anchor="end")
fig.save(__file__)
