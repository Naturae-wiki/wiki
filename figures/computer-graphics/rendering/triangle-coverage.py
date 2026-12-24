"""Pixel centres covered by the triangle (1,1), (9,3), (4,8) under the top-left rule.
Used by content/computer-graphics/rendering/line-and-triangle-rasterisation.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

A, B, C = (1, 1), (9, 3), (4, 8)
U = 40
P = lambda p: (40 + U * p[0], 20 + U * p[1])


def edge(p, q, x):
    return (q[0] - p[0]) * (x[1] - p[1]) - (q[1] - p[1]) * (x[0] - p[0])


d = Diagram(660, 400)
count = {"in": 0, "on": 0}
for j in range(9):
    for i in range(10):
        c = (i + .5, j + .5)
        e = [(edge(p, q, c), q[1] < p[1] or (q[1] == p[1] and q[0] > p[0])) for p, q in ((B, C), (C, A), (A, B))]
        x, y = P(c)
        inside = all(v > 0 or (v == 0 and ok) for v, ok in e)
        d.box(x - U / 2, y - U / 2, U, U, fill=PALE["blue"] if inside else "#ffffff", stroke=GREY, lw=.7)
        if inside:
            count["in"] += 1
            d.node(x, y, r=5, fill=BLUE, stroke=BLUE)
        elif min(v for v, _ in e) == 0:
            count["on"] += 1
        else:
            d.node(x, y, r=2, stroke=GREY, lw=1)
        if not inside and min(v for v, _ in e) == 0:
            for s in (1, -1):
                d.shapes.append(f'<path d="M{x - 6} {y - 6 * s} L{x + 6} {y + 6 * s}" stroke="{RED}" stroke-width="2.5"/>')
pts = " ".join(f"{x},{y}" for x, y in map(P, (A, B, C)))
d.shapes.append(f'<polygon points="{pts}" fill="none" stroke="{INK}" stroke-width="2"/>')
for n, p, dx, dy in (("A", A, -12, -10), ("B", B, 14, -8), ("C", C, -4, 15)):
    x, y = P(p)
    d.text(x + dx, y + dy, n, bold=True, size=16)
d.node(470, 130, r=5, fill=BLUE, stroke=BLUE)
d.text(485, 130, f"drawn: {count['in']} pixels", anchor="start", size=13)
for s in (1, -1):
    d.shapes.append(f'<path d="M464 {160 - 6 * s} L476 {160 + 6 * s}" stroke="{RED}" stroke-width="2.5"/>')
d.text(485, 160, f"on edge BC: {count['on']}, not drawn", anchor="start", size=13)
d.node(470, 190, r=2, stroke=GREY, lw=1)
d.text(485, 190, "centre outside", anchor="start", size=13)
d.save(__file__)
