"""Depth-first search of a directed graph: edge classes, and the discovery-finish interval of each vertex (computed).
Used by algorithms-and-data-structures/graph-algorithms/depth-first-search."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, PALE

adj = {"A": "BCD", "B": "D", "C": "D", "D": "B", "E": "CF", "F": ""}
disc, fin, kind, depth, clock = {}, {}, {}, {}, 0


def visit(v, k):
    global clock
    clock += 1
    disc[v], depth[v] = clock, k
    for u in adj[v]:
        if u not in disc:
            kind[v, u] = "tree"
            visit(u, k + 1)
        elif u not in fin:
            kind[v, u] = "back"
        else:
            kind[v, u] = "forward" if disc[v] < disc[u] else "cross"
    clock += 1
    fin[v] = clock


for v in adj:
    if v not in disc:
        visit(v, 0)

d = Diagram(720, 420)
P = {"A": (150, 45), "B": (60, 135), "C": (240, 135), "D": (150, 215), "E": (400, 45), "F": (400, 170)}
STYLE = {"tree": (INK, 3, None), "back": (RED, 1.8, "7 4"), "forward": (BLUE, 1.8, "2 3"), "cross": (OCHRE, 1.8, "9 3 2 3")}
for (v, u), k in kind.items():
    c, lw, dash = STYLE[k]
    d.edge(P[v], P[u], r=20, arrow=True, color=c, lw=lw, dash=dash, bend=16 if (v, u) in (("B", "D"), ("D", "B")) else 0)
for v, p in P.items():
    d.node(*p, v, r=20, bold=True)
    dx = -28 if v == "B" else 28
    d.text(p[0] + dx, p[1] + (12 if v == "C" else -12), f"{disc[v]}/{fin[v]}", size=13, anchor="end" if dx < 0 else "start")
for i, (k, (c, lw, dash)) in enumerate(STYLE.items()):
    y = 60 + 38 * i
    d.line([(505, y), (560, y)], color=c, lw=lw, dash=dash, arrow=True)
    d.text(572, y, k + " edge", size=13, anchor="start")
X = lambda t: 60 + 50 * (t - 1)
for t in range(1, 13):
    d.line([(X(t), 262), (X(t), 385)], color="#ddd7cf", lw=1)
    d.text(X(t), 398, t, size=12)
for v in adj:
    d.box(X(disc[v]), 268 + 38 * depth[v], X(fin[v]) - X(disc[v]), 28, v, fill=PALE[["blue", "ochre", "green"][depth[v]]], bold=True)
d.text(680, 398, "time", size=13)
d.save(__file__)
