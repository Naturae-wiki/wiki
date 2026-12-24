"""Three assignment steps of k-means on six points, with the centres used and the boundary between them.
Used by machine-learning/classical-models/k-means-clustering."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

P = [(1, 1), (1, 3), (2, 2), (5, 2), (6, 4), (7, 3)]
C = [(1, 1), (2, 2)]
S, W = 34, 272  # pixels per unit, panel width
d = Diagram(3 * W + 20, 270)


def px(k, p):
    return 18 + k * W + S * p[0], 222 - S * p[1]


def boundary(a, b):
    """Ends of the perpendicular bisector of a and b inside the box 0..7.3 by 0..4.8."""
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    ux, uy = -(b[1] - a[1]), b[0] - a[0]
    lo, hi = -1e9, 1e9
    for m, u, top in ((mx, ux, 7.3), (my, uy, 4.8)):
        if abs(u) > 1e-9:
            s, t = sorted((-m / u, (top - m) / u))
            lo, hi = max(lo, s), min(hi, t)
    return [(mx + s * ux, my + s * uy) for s in (lo, hi)]


for k in range(3):
    dist = [[(x - a) ** 2 + (y - b) ** 2 for a, b in C] for x, y in P]
    own = [r.index(min(r)) for r in dist]
    d.box(18 + k * W, 222 - 4.8 * S, 7.3 * S, 4.8 * S, stroke=GREY, lw=1)
    d.line([px(k, p) for p in boundary(*C)], color=GREY, dash="5 4")
    for j, c in enumerate(C):
        x, y = px(k, c)
        colour = (RED, BLUE)[j]
        d.shapes.append(f'<path d="M{x-9:.1f} {y:.1f} H{x+9:.1f} M{x:.1f} {y-9:.1f} V{y+9:.1f}" '
                        f'stroke="{colour}" stroke-width="3.5"/>')
        d.text(x + (13 if (k, j) != (2, 0) else -6), y + {(2, 0): 20, (1, 1): -14}.get((k, j), 15), f"c{'₁₂'[j]}", color=colour, bold=True, anchor="start")
    for p, o in zip(P, own):
        x, y = px(k, p)
        if o == 0:
            d.node(x, y, r=5.5, fill="none", stroke=RED, lw=2)
        else:
            d.box(x - 5, y - 5, 10, 10, fill="none", stroke=BLUE, lw=2)
    J = sum(min(r) for r in dist)
    d.text(18 + k * W, 30, f"Assignment {k + 1}: J = {J:.2f}", anchor="start", bold=True)
    C = [tuple(sum(p[i] for p, o in zip(P, own) if o == j) / own.count(j) for i in (0, 1)) for j in (0, 1)]
d.node(30, 250, r=5.5, stroke=RED, lw=2)
d.text(42, 250, "nearest to c₁", size=13, anchor="start")
d.box(150, 245, 10, 10, stroke=BLUE, lw=2)
d.text(167, 250, "nearest to c₂", size=13, anchor="start")
d.text(280, 250, "+  centre", size=13, anchor="start")
d.line([(370, 250), (400, 250)], color=GREY, dash="5 4")
d.text(407, 250, "equally far from both centres", size=13, anchor="start")
d.save(__file__)
