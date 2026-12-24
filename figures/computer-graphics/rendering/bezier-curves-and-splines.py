"""De Casteljau construction of a cubic at t = 1/2. Used by bezier-curves-and-splines."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

P = [(0, 0), (0, 4), (4, 4), (8, 0)]
d = Diagram(660, 370)


def px(p):
    return 70 + 64 * p[0], 310 - 64 * p[1]


def levels(pts, t):
    out = [pts]
    while len(pts) > 1:
        pts = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(pts, pts[1:])]
        out.append(pts)
    return out


L = levels(P, 0.5)
for pts, col, dash in zip(L, (GREY, BLUE, OCHRE), (None, "6 4", None)):
    d.line([px(p) for p in pts], color=col, dash=dash)
d.line([px(levels(P, k / 60)[-1][0]) for k in range(61)], color=INK, lw=3)
for pts, col in zip(L, (GREY, BLUE, OCHRE, RED)):
    for p in pts:
        d.node(*px(p), r=6 if col == RED else 4.5, fill=col, stroke=col)
for i, (dx, dy) in enumerate(((0, 22), (0, -20), (0, -20), (0, 22))):
    x, y = px(P[i])
    d.text(x + dx, y + dy, f"p{'₀₁₂₃'[i]} ({P[i][0]}, {P[i][1]})")
x, y = px(L[3][0])
d.text(x, y + 26, "B(1/2) = (2.5, 3)", color=RED)
d.save(__file__)
