"""Voronoi diagram and Delaunay triangulation of five sites, computed by brute force
(page: voronoi-diagrams-and-delaunay-triangulation)."""
import math
import sys
from itertools import combinations
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

S = {"A": (0, 0), "B": (4, -2), "C": (8, 0), "D": (4, 3), "E": (10, 6)}
BOX = (-2, -4, 12, 8)
d = Diagram(720, 620)
T = lambda p: (10 + 50 * (p[0] + 2), 610 - 50 * (p[1] + 4))


def centre(a, b, c):
    (ax, ay), (bx, by), (cx, cy) = a, b, c
    D = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    f = [p[0] ** 2 + p[1] ** 2 for p in (a, b, c)]
    return ((f[0] * (by - cy) + f[1] * (cy - ay) + f[2] * (ay - by)) / D,
            (f[0] * (cx - bx) + f[1] * (ax - cx) + f[2] * (bx - ax)) / D)


def cell(k):
    """Polygon of the cell, clipped to BOX, by cutting with one bisector at a time."""
    x0, y0, x1, y1 = BOX
    poly, p = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], S[k]
    for j, q in S.items():
        if j == k:
            continue
        g = lambda x: math.dist(x, p) ** 2 - math.dist(x, q) ** 2
        out = []
        for a, b in zip(poly, poly[1:] + poly[:1]):
            if g(a) <= 0:
                out.append(a)
            if g(a) * g(b) < 0:
                t = g(a) / (g(a) - g(b))
                out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
        poly = out
    return poly


drawn = set()
for k in S:
    c = cell(k)
    for a, b in zip(c, c[1:] + c[:1]):
        frame = any(abs(a[i] - v) < 1e-9 and abs(b[i] - v) < 1e-9 for i, v in ((0, BOX[0]), (1, BOX[1]), (0, BOX[2]), (1, BOX[3])))
        key = frozenset((round(p[0], 6), round(p[1], 6)) for p in (a, b))
        if not frame and key not in drawn:  # each edge belongs to two cells: draw it once
            drawn.add(key)
            d.line([T(a), T(b)], color=BLUE, lw=1.8, dash="7 4")
for t in combinations(S, 3):
    c = centre(*(S[k] for k in t))
    r = math.dist(c, S[t[0]])
    if all(math.dist(c, S[k]) > r + 1e-9 for k in S if k not in t):
        d.line([T(S[k]) for k in t + t[:1]], color=INK, lw=2.2)
        x, y = T(c)
        if t == ("A", "B", "D"):
            d.shapes.append(f'<circle cx="{x}" cy="{y}" r="{50 * r:.1f}" fill="none" stroke="{OCHRE}" stroke-width="1.8" stroke-dasharray="2 4"/>')
        d.box(x - 5, y - 5, 10, 10, fill=BLUE, stroke=BLUE)
off = {"A": (-16, 0), "B": (0, 20), "C": (18, 4), "D": (0, -18), "E": (16, -10)}
for k, p in S.items():
    x, y = T(p)
    d.node(x, y, r=5, fill=INK)
    d.text(x + off[k][0], y + off[k][1], k, size=16, bold=True)
d.save(__file__)
