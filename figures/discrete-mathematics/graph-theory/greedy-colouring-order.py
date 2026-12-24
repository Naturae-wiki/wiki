"""Greedy colouring of the crown graph on eight vertices in two different orders.
Used by discrete-mathematics/graph-theory/graph-colouring."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE


def greedy(adj, order):
    col = {}
    for v in order:
        used = {col[u] for u in adj[v] if u in col}
        col[v] = next(c for c in range(1, len(adj) + 1) if c not in used)
    return col


L, Rr = ["a1", "a2", "a3", "a4"], ["b1", "b2", "b3", "b4"]
adj = {v: [u for u in L + Rr if u[0] != v[0] and u[1] != v[1]] for v in L + Rr}
FILL = {1: PALE["blue"], 2: PALE["ochre"], 3: PALE["green"], 4: PALE["red"]}
d = Diagram(660, 350)
for x0, order, title in ((95, L + Rr, "order a1 a2 a3 a4 b1 b2 b3 b4"),
                         (425, [v for p in zip(L, Rr) for v in p], "order a1 b1 a2 b2 a3 b3 a4 b4")):
    col = greedy(adj, order)
    pos = {v: (x0 + (0 if v[0] == "a" else 140), 70 + 65 * (int(v[1]) - 1)) for v in adj}
    for v in L:
        for u in adj[v]:
            d.edge(pos[v], pos[u], color=GREY)
    for v, (x, y) in pos.items():
        d.node(x, y, col[v], fill=FILL[col[v]], bold=True, size=16)
        d.text(x + (-32 if v[0] == "a" else 32), y, v)
    d.text(x0 + 70, 22, title)
    d.text(x0 + 70, 315, f"{max(col.values())} colours", bold=True)
d.save(__file__)
