"""Balanced strings, binary trees and pentagon triangulations of size 3, matched by (A)B.
Used by discrete-mathematics/combinatorics/catalan-numbers."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

import math


def trees(n):
    if n == 0:
        return [None]
    return [(a, b) for k in range(n) for a in trees(k) for b in trees(n - 1 - k)]


def size(t):
    return 0 if t is None else 1 + size(t[0]) + size(t[1])


def word(t):
    return "" if t is None else "(" + word(t[0]) + ")" + word(t[1])


def triangles(t, i, j):
    if t is None:
        return []
    m = i + size(t[0]) + 1
    return [(i, m, j)] + triangles(t[0], i, m) + triangles(t[1], m, j)


d = Diagram(760, 350)


def draw(t, x, y, root=True):
    for sub, s in ((t[0], -1), (t[1], 1)):
        if sub is not None:
            d.line([(x, y), (x + 22 * s, y + 38)])
            draw(sub, x + 22 * s, y + 38, False)
    d.node(x, y, r=8, fill=INK if root else "#ffffff")


for c, t in enumerate(trees(3)):
    x = 84 + 148 * c
    d.text(x, 25, word(t), size=18, mono=True)
    lean = (size(t[0]) - size(t[1])) * 10
    draw(t, x + lean, 70)
    # vertex 0 lower left, then clockwise to vertex 4 lower right
    P = [(x + 46 * math.cos(math.radians(234 - 72 * i)), 266 - 46 * math.sin(math.radians(234 - 72 * i)))
         for i in range(5)]
    for k, tri in enumerate(triangles(t, 0, 4)):
        path = " L".join("%.1f %.1f" % P[v] for v in tri)
        d.shapes.append(f'<path d="M{path} Z" fill="{PALE["ochre"] if k == 0 else "#ffffff"}" '
                        f'stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>')
    for i in range(5):
        a = math.radians(234 - 72 * i)
        d.text(x + 60 * math.cos(a), 266 - 60 * math.sin(a), i, size=13)
d.save(__file__)
