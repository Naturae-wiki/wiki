"""Dijkstra's algorithm from S: the graph with final distances and tree edges, and the estimates after each step (computed).
Used by algorithms-and-data-structures/graph-algorithms/dijkstra-algorithm."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, PALE

graph = {"S": {"A": 4, "B": 1}, "A": {"C": 1, "D": 5}, "B": {"A": 2, "C": 5}, "C": {"D": 3}, "D": {}, "E": {"D": 1}}
INF = float("inf")
dist, parent, done, rows = {v: INF for v in graph} | {"S": 0}, {}, [], []
while True:
    v = min((v for v in graph if v not in done), key=dist.get)
    if dist[v] == INF:
        break
    done.append(v)
    changed = {v2 for v2, w in graph[v].items() if dist[v] + w < dist[v2]}
    for u in changed:
        dist[u], parent[u] = dist[v] + graph[v][u], v
    rows.append((v, dict(dist), changed, list(done)))

d = Diagram(720, 460)
P = {"S": (70, 115), "A": (240, 45), "B": (240, 185), "C": (420, 185), "D": (560, 45), "E": (650, 185)}
for v in graph:
    for u, w in graph[v].items():
        tree = parent.get(u) == v
        d.edge(P[v], P[u], w, r=20, arrow=True, lw=3.5 if tree else 1.5, dash=None if tree else "5 4", size=14)
for v, (x, y) in P.items():
    d.node(x, y, v, r=20, bold=True, fill=PALE["blue"] if v in done else "#ffffff")
    d.text(x, y - 31 if v in "SAD" else y + 32, f"distance {dist[v]}" if dist[v] < INF else "unreachable", size=13)
x0, y0, w, h = 60, 245, 100, 32
d.cells(x0, y0, ["settled"] + list(graph)[:0], w=w, h=h, bold=True)
for j, v in enumerate(graph):
    d.box(x0 + w + 80 * j, y0, 80, h, v, bold=True)
for i, (v, ds, changed, dn) in enumerate(rows):
    y = y0 + h * (i + 1)
    d.box(x0, y, w, h, f"{v} at {ds[v]}")
    for j, u in enumerate(graph):
        s = "∞" if ds[u] == INF else ds[u]
        d.box(x0 + w + 80 * j, y, 80, h, f"{s} via {v}" if u in changed else s, bold=u in changed,
              fill=PALE["blue"] if u in dn else "#ffffff")
d.save(__file__)
