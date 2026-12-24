"""The strip around the dividing line for eight points, with distances computed here (page: closest-pair-of-points)."""
import math
import sys
from itertools import combinations
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

P = [(0, 3), (2, 7), (3, 1), (5, 4), (6, 5), (8, 1), (9, 8), (12, 4)]
m = P[3][0]
near = lambda pts: min(combinations(pts, 2), key=lambda c: math.dist(*c))
delta = min(math.dist(*near(P[:4])), math.dist(*near(P[4:])))
d = Diagram(700, 470)
T = lambda x, y: (60 + 46 * x, 410 - 42 * y)
x0, x1 = T(m - delta, 0)[0], T(m + delta, 0)[0]
d.box(x0, 40, x1 - x0, 385, fill=PALE["blue"], stroke=BLUE, dash="5 4", lw=1)
mx = T(m, 0)[0]
d.shapes.append(f'<path d="M{mx} 40 V425" stroke="{INK}" stroke-width="1.8" stroke-dasharray="8 4"/>')
d.text(mx, 25, "x = 5", size=14)
for a, b in ((x0, mx), (mx, x1)):
    d.text((a + b) / 2, 445, f"δ = √13 ≈ {delta:.2f}", size=13)
def seg(pair, color, lw, dash):
    (a, b), (c, e) = T(*pair[0]), T(*pair[1])
    d.shapes.append(f'<path d="M{a} {b} L{c} {e}" stroke="{color}" stroke-width="{lw}" stroke-dasharray="{dash}"/>')
seg(near(P[:4]), GREY, 1.5, "3 3")
seg(near(P[4:]), GREY, 1.5, "3 3")
best = near(P)
seg(best, RED, 3, "none")
for p in P:
    inside = abs(p[0] - m) < delta
    x, y = T(*p)
    d.node(x, y, r=6, fill=(RED if p in best else INK) if inside else "#ffffff")
    if p in ((5, 4), (8, 1)):
        d.text(x - 10, y + 18, f"({p[0]}, {p[1]})", size=13, anchor="end")
    elif p == (6, 5):
        d.text(x + 12, y + 8, "(6, 5)", size=13, anchor="start")
    else:
        d.text(x + 11, y - 10, f"({p[0]}, {p[1]})", size=13, anchor="start")
d.save(__file__)
