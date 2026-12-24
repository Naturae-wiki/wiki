"""Median of medians on 35 distinct numbers: which elements are known to lie on each side of the pivot.

Used by algorithms-and-data-structures/searching-and-sorting/order-statistics-and-selection.
"""
import random
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, BLUE, OCHRE, PALE

random.seed(18)
a = random.sample(range(1, 100), 35)
groups = sorted((sorted(a[i:i + 5]) for i in range(0, 35, 5)), key=lambda g: g[2])
p = groups[3][2]
print("pivot", p, "rank", sorted(a).index(p) + 1, "median", sorted(a)[17])

W, H, GX, GY, X0, Y0 = 50, 34, 16, 10, 110, 48
d = Diagram(X0 + 7 * (W + GX) + 180, Y0 + 5 * (H + GY) + 10)
for c, g in enumerate(groups):
    x = X0 + c * (W + GX)
    d.text(x + W / 2, 24, f"group {c + 1}", size=13)
    for r, v in enumerate(g):
        y = Y0 + r * (H + GY)
        low, high = c <= 3 and r <= 2, c >= 3 and r >= 2
        fill = PALE["blue"] if low else PALE["ochre"] if high else "#ffffff"
        d.box(x, y, W, H, v, fill=fill, size=16, bold=r == 2)
        if low:
            assert v <= p
            d.shapes.append(f'<circle cx="{x + 8}" cy="{y + 8}" r="3" fill="{BLUE}"/>')
        if high:
            assert v >= p
            d.box(x + W - 12, y + H - 8, 8, 3, fill=OCHRE, stroke=OCHRE, lw=1)
        if v == p:
            d.box(x - 5, y - 4, W + 10, H + 8, lw=2.5)
yr = lambda r: Y0 + r * (H + GY) + H / 2
d.text(X0 - 14, yr(2), "medians", size=14, anchor="end", bold=True)
d.text(X0 - 14, yr(0), "smallest", size=13, anchor="end")
d.text(X0 - 14, yr(4), "largest", size=13, anchor="end")
xr = X0 + 7 * (W + GX) + 4
d.box(xr, yr(0) - 10, 20, 20, fill=PALE["blue"])
d.shapes.append(f'<circle cx="{xr + 6}" cy="{yr(0) - 4}" r="3" fill="{BLUE}"/>')
d.text(xr + 28, yr(0), f"12 are at most {p}", size=13, anchor="start")
d.box(xr, yr(4) - 10, 20, 20, fill=PALE["ochre"])
d.box(xr + 9, yr(4) + 4, 8, 3, fill=OCHRE, stroke=OCHRE, lw=1)
d.text(xr + 28, yr(4), f"12 are at least {p}", size=13, anchor="start")
d.box(xr, yr(1) - 10, 20, 20, fill="#ffffff")
d.text(xr + 28, yr(1), "not known", size=13, anchor="start")
d.save(__file__)
