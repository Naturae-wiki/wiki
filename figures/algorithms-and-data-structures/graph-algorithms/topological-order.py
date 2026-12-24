"""The recipe graph with its in-degrees, and the same edges drawn along the order found by Kahn's algorithm (computed).
Used by algorithms-and-data-structures/graph-algorithms/topological-sorting."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from collections import deque
from diagram import Diagram, INK, PALE

adj = {"A": "D", "B": "C", "C": "F", "D": "G", "E": "F", "F": "G", "G": ""}
name = dict(A="boil water", B="chop onion", C="fry onion", D="cook pasta", E="open tomatoes", F="simmer sauce", G="mix")
indeg = {v: sum(v in adj[u] for u in adj) for v in adj}
left, order = dict(indeg), []
ready = deque(v for v in adj if left[v] == 0)
while ready:
    v = ready.popleft()
    order.append(v)
    for u in adj[v]:
        left[u] -= 1
        if left[u] == 0:
            ready.append(u)

d = Diagram(720, 420)
P = {"A": (90, 50), "D": (300, 50), "B": (90, 125), "C": (300, 125), "E": (90, 200), "F": (480, 165), "G": (640, 105)}
for v in adj:
    for u in adj[v]:
        d.edge(P[v], P[u], arrow=True)
for v, (x, y) in P.items():
    d.node(x, y, v, bold=True, fill=PALE["ochre"] if indeg[v] == 0 else "#ffffff")
    d.text(x, y + 29, name[v], size=13)
    d.text(x - 24, y - 17, indeg[v], size=13)
d.text(20, 262, "The same graph in the order found:", size=13, anchor="start")
X = {v: 60 + 100 * i for i, v in enumerate(order)}
Y = 350
for v in adj:
    for u in adj[v]:
        gap = order.index(u) - order.index(v)
        d.edge((X[v], Y), (X[u], Y), arrow=True, bend=0 if gap == 1 else (1 if v in "ACF" or v == "D" else -1) * 13 * gap)
for i, v in enumerate(order):
    d.node(X[v], Y, v, bold=True, fill=PALE["ochre"] if indeg[v] == 0 else "#ffffff")
    d.text(X[v] + 24, Y + 20, i + 1, size=12)
d.save(__file__)
