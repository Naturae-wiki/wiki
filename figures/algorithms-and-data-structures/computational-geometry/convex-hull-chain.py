"""Monotone chain on eight points: before and after (4, 0) is added, and the finished hull.

Used by content/algorithms-and-data-structures/computational-geometry/convex-hull.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

S = sorted([(0, 1), (1, 0), (1, 3), (2, 2), (3, 1), (3, 4), (4, 0), (5, 3)])


def turn(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def half(points):
    chain, states = [], []
    for c in points:
        popped = []
        while len(chain) >= 2 and turn(chain[-2], chain[-1], c) <= 0:
            popped.append(chain.pop())
        chain.append(c)
        states.append((list(chain), popped))
    return states


low, up = half(S), half(S[::-1])
k = S.index((4, 0))
d = Diagram(780, 290)
OFF = {(0, 1): (-14, -14), (1, 0): (0, 18), (1, 3): (-10, -16), (2, 2): (4, -16), (3, 1): (24, -12),
       (3, 4): (0, -16), (4, 0): (4, 18), (5, 3): (0, -16)}


def panel(x0, title, chain, popped=(), upper=None):
    at = {p: (x0 + 38 * p[0], 235 - 42 * p[1]) for p in S}
    d.text(x0 + 95, 20, title, bold=True, size=14)
    d.line([at[p] for p in chain], color=BLUE, lw=3)
    if upper:
        d.line([at[p] for p in upper], color=INK, lw=2, dash="6 4")
    for p in S:
        x, y = at[p]
        if p in popped:
            for s in (1, -1):
                d.line([(x - 7, y - 7 * s), (x + 7, y + 7 * s)], color=RED, lw=3)
        else:
            d.node(x, y, r=5, fill=BLUE if p in chain or p in (upper or ()) else "#ffffff")
        d.text(x + OFF[p][0], y + OFF[p][1], f"{p[0]},{p[1]}", size=12, color=RED if p in popped else INK)


panel(35, "before (4, 0)", low[k - 1][0])
panel(295, "(4, 0) pops two points", *low[k])
panel(555, "finished hull", low[-1][0], (), up[-1][0])
d.save(__file__)
