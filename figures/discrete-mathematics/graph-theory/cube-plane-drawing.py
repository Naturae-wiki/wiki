"""The cube graph drawn in projection (crossings computed) and without crossings, with its six faces numbered.
Used by discrete-mathematics/graph-theory/planar-graphs."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))

from itertools import combinations
from diagram import Diagram, RED, GREY, PALE

outer = [(0, 0), (1, 0), (1, 1), (0, 1)]
E = [(i, (i + 1) % 4) for i in range(4)] + [(i + 4, (i + 1) % 4 + 4) for i in range(4)] + [(i, i + 4) for i in range(4)]
left = [(50 + 150 * x, 110 + 150 * y) for x, y in outer] + [(130 + 150 * x, 50 + 150 * y) for x, y in outer]
right = [(410 + 230 * x, 45 + 230 * y) for x, y in outer] + [(485 + 80 * x, 120 + 80 * y) for x, y in outer]


def crossing(p, q, r, s):
    den = (q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0])
    if den == 0:
        return None
    t = ((r[0] - p[0]) * (s[1] - r[1]) - (r[1] - p[1]) * (s[0] - r[0])) / den
    u = ((r[0] - p[0]) * (q[1] - p[1]) - (r[1] - p[1]) * (q[0] - p[0])) / den
    return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])) if 0 < t < 1 and 0 < u < 1 else None


def crossings(P):
    found = [crossing(P[a], P[b], P[c], P[e]) for (a, b), (c, e) in combinations(E, 2) if len({a, b, c, e}) == 4]
    return [x for x in found if x]


d = Diagram(700, 330)
assert len(crossings(left)) == 2 and not crossings(right)
for P in (left, right):
    for a, b in E:
        d.edge(P[a], P[b], r=14)
    for i, p in enumerate(P):
        d.node(*p, i + 1, r=14, fill=PALE["blue"] if i < 4 else "#ffffff", size=13)
for x, y in crossings(left):
    d.shapes.append(f'<circle cx="{x}" cy="{y}" r="9" fill="none" stroke="{RED}" stroke-width="2"/>')
for s, (x, y) in {"A": (525, 160), "B": (525, 82), "C": (602, 160), "D": (525, 238), "E": (448, 160), "F": (675, 160)}.items():
    d.text(x, y, s, size=17, bold=True, color=RED)
d.text(165, 310, f"{len(crossings(left))} crossings (ringed)", size=13)
d.text(525, 310, "no crossings: 6 faces, F is the outer one", size=13)
d.save(__file__)
