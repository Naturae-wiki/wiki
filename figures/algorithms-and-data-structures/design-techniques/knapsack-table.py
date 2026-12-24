"""Knapsack table for four items and capacity 8, with the path that recovers the optimal choice (computed).
Used by algorithms-and-data-structures/design-techniques/dynamic-programming."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

ITEMS, W = [(2, 3), (3, 4), (4, 6), (5, 7)], 8
f = [[0] * (W + 1)]
for w, v in ITEMS:
    p = f[-1]
    f.append([max(p[j], p[j - w] + v) if j >= w else p[j] for j in range(W + 1)])

d = Diagram(720, 300)
X0, Y0, CW, CH = 210, 60, 52, 42
C = lambda i, j: (X0 + CW * (j + .5), Y0 + CH * (i + .5))
d.text(X0 + CW * 4.5, 14, "capacity j", size=14)
for j in range(W + 1):
    d.text(C(0, j)[0], 44, j, size=14, bold=True)
path, j = [(4, W)], W
for i in range(4, 0, -1):
    taken = f[i][j] != f[i - 1][j]
    if taken:
        j -= ITEMS[i - 1][0]
    path.append((i - 1, j))
for i, row in enumerate(f):
    y = Y0 + CH * (i + .5)
    lab = "no items" if i == 0 else f"items 1 to {i}" if i > 1 else "item 1"
    d.text(105, y - (0 if i == 0 else 8), lab, size=13)
    if i:
        d.text(105, y + 9, f"new: weight {ITEMS[i-1][0]}, value {ITEMS[i-1][1]}", size=12, color=GREY)
    for k, v in enumerate(row):
        on = (i, k) in path
        d.box(X0 + CW * k, Y0 + CH * i, CW, CH, fill=PALE["ochre"] if on else "#ffffff", stroke=GREY, lw=1)
        d.text(C(i, k)[0], C(i, k)[1], v, size=15, bold=on)
for (i, a), (k, b) in zip(path, path[1:]):
    (x0, y0), (x1, y1) = C(i, a), C(k, b)
    if a == b:
        pts = [(x0, y0 - 11), (x1, y1 + 12)]
    else:
        pts = [(x0 - 12, y0 - 5), (x1 + 13, y1 + 6)]
    d.shapes.append(f'<path d="M{pts[0][0]} {pts[0][1]} L{pts[1][0]} {pts[1][1]}" stroke="{RED}" stroke-width="2"/>')
    import math
    d._head(*pts[1], math.atan2(pts[1][1] - pts[0][1], pts[1][0] - pts[0][0]), RED)
d.text(X0 + CW * 4.5, 286, "slanted arrow: item taken, value added; vertical arrow: item left out", size=13)
d.save(__file__)
