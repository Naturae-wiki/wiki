"""Feasible polygon of: maximise 4x + 5y with x + 2y <= 10, 3x + 2y <= 18, x, y >= 0; level lines of
the objective and the path of the simplex method. Vertices are computed by intersecting constraints.
Used by algorithms-and-data-structures/design-techniques/linear-programming."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
from itertools import combinations
from fractions import Fraction as F

cons = [(1, 2, 10), (3, 2, 18), (-1, 0, 0), (0, -1, 0)]
V = []
for (a, b, p), (c, e, q) in combinations(cons, 2):
    det = a * e - b * c
    if det:
        v = (F(p * e - b * q, det), F(a * q - p * c, det))
        if all(s * v[0] + t * v[1] <= r for s, t, r in cons):
            V.append(v)
V.sort(key=lambda v: __import__("math").atan2(v[1] - 1, v[0] - 1))
W, Hh, S = 11.0, 9.6, 48
d = Diagram(660, 540)
P = d.axes(60, 490, W * S, Hh * S - 10, [(i / W, i) for i in range(0, 11, 2)],
           [(i / (Hh - 10 / S), i) for i in range(2, 9, 2)], "x")
d.text(44, 38, "y", size=13)
px = lambda x, y: (60 + float(x) * S, 490 - float(y) * S)
poly = [px(*v) for v in V]
d.lines.insert(0, '<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in poly) + f' Z" fill="{PALE["blue"]}"/>')
d.line([px(0, 5), px(10, 0)], color=BLUE)
d.line([px(0, 9), px(6, 0)], color=BLUE)
d.text(*px(7.9, 1.4), "x + 2y = 10", color=BLUE, anchor="start", size=13)
d.text(*px(1.05, 8.0), "3x + 2y = 18", color=BLUE, anchor="start", size=13)
for z, (x0, x1) in ((20, (0, 5)), (31, (0, 6.2)), (40, (0, 5.7))):
    d.line([px(x0, (z - 4 * x0) / 5), px(x1, (z - 4 * x1) / 5)], color=OCHRE, dash="6 4")
d.text(*px(1.05, 2.2), "4x + 5y = 20", color=OCHRE, size=13)
d.text(*px(6.3, 0.8), "4x + 5y = 31", color=OCHRE, size=13, anchor="start")
d.text(*px(5.2, 4.3), "4x + 5y = 40, no feasible point", color=OCHRE, size=13, anchor="start")
path = [(0, 0), (0, 5), (4, 3)]
for a, b in zip(path, path[1:]):
    d.line([px(*a), px(*b)], color=RED, lw=3)
    (x0, y0), (x1, y1) = px(*a), px(*b)
    d._head(x0 + .6 * (x1 - x0), y0 + .6 * (y1 - y0), __import__("math").atan2(y1 - y0, x1 - x0), RED, size=13)
for v in V:
    d.node(*px(*v), r=5, fill=INK)
off = {(0, 0): (42, -14), (6, 0): (36, -14), (4, 3): (36, -20), (0, 5): (48, 48)}
for v in V:
    x, y = px(*v)
    dx, dy = off[(int(v[0]), int(v[1]))]
    d.text(x + dx, y + dy, f"({v[0]}, {v[1]}): {4 * v[0] + 5 * v[1]}", size=13, bold=True)
d.text(*px(1.2, 1.05), "feasible region", size=13, anchor="start")
d.save(__file__)
print(V)
