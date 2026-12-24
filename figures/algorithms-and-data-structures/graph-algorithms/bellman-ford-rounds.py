"""Bellman-Ford on five vertices with one negative edge: the graph and the estimates after each round.

Used by algorithms-and-data-structures/graph-algorithms/bellman-ford-algorithm.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, BLUE, RED, GREY, PALE

edges = [("C", "D", 3), ("D", "B", 1), ("A", "C", 2), ("B", "A", -3), ("S", "A", 4), ("S", "B", 5)]
V, INF = "SABCD", float("inf")
dist = {v: INF for v in V}
dist["S"], parent, rows = 0, {}, []
rows.append(dict(dist))
for _ in range(5):
    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            dist[v], parent[v] = dist[u] + w, u
    rows.append(dict(dist))

d = Diagram(700, 320)
pos = {"S": (40, 160), "A": (160, 80), "B": (160, 240), "C": (300, 80), "D": (300, 240)}
for u, v, w in edges:
    tree = parent.get(v) == u
    s = str(w).replace("-", "−")
    d.edge(pos[u], pos[v], s, arrow=True, lw=3 if tree else 1.3, color=BLUE if tree else INK, size=15)
for v, p in pos.items():
    d.node(*p, v, bold=True)

X, Y, W, H = 440, 50, 48, 36
for j, v in enumerate(V):
    d.text(X + j * W + W / 2, Y - 16, v, size=15, bold=True)
for i, row in enumerate(rows):
    d.text(X - 12, Y + i * H + H / 2, "start" if i == 0 else f"round {i}", size=14, anchor="end")
    for j, v in enumerate(V):
        new = i > 0 and rows[i - 1][v] != row[v]
        d.box(X + j * W, Y + i * H, W, H, "∞" if row[v] == INF else row[v],
              fill=PALE["ochre"] if new else "#ffffff", bold=new, size=15, stroke=GREY)
d.save(__file__)
