"""Breadth-first search from A: layers, tree edges and the queue after each vertex is processed (computed).
Used by algorithms-and-data-structures/graph-algorithms/breadth-first-search."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from collections import deque
from diagram import Diagram, INK, GREY, PALE

adj = {"A": "BC", "B": "AD", "C": "ADE", "D": "BCEF", "E": "CDF", "F": "DEG", "G": "F", "H": "I", "I": "H"}
dist, parent, queue, states = {"A": 0}, {}, deque("A"), [("start", "A")]
while queue:
    v = queue.popleft()
    for u in adj[v]:
        if u not in dist:
            dist[u], parent[u] = dist[v] + 1, v
            queue.append(u)
    states.append((v, "".join(queue)))

d = Diagram(720, 470)
P = {"A": (60, 125), "B": (180, 70), "C": (180, 180), "D": (300, 70), "E": (300, 180), "F": (420, 125),
     "G": (540, 125), "H": (650, 70), "I": (650, 180)}
for k in range(5):
    d.box(60 + 120 * k - 38, 32, 76, 186, fill=PALE["blue"] if k % 2 == 0 else PALE["grey"], stroke="none")
    d.text(60 + 120 * k, 16, f"distance {k}", size=13)
d.text(650, 16, "not reached", size=13)
d.lines, d.shapes = d.shapes, []  # bands go under the edges
for v in adj:
    for u in adj[v]:
        if v < u:
            tree = parent.get(u) == v or parent.get(v) == u
            d.edge(P[v], P[u], lw=3.5 if tree else 1.5, dash=None if tree else "5 4")
for v, p in P.items():
    d.node(*p, v, bold=True)
d.text(150, 246, "processed", size=13, bold=True)
d.text(300, 246, "queue afterwards, front at the left", size=13, bold=True, anchor="start")
for k, (v, q) in enumerate(states):
    y = 260 + 25 * k
    d.text(150, y + 11, v, size=13)
    for i, u in enumerate(q):
        d.box(300 + 60 * i, y, 56, 22, f"{u}: {dist[u]}", size=13, fill=PALE["blue"] if dist[u] % 2 == 0 else PALE["grey"])
    if not q:
        d.text(300, y + 11, "empty", size=13, anchor="start")
d.save(__file__)
