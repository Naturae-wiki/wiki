"""Edmonds-Karp on a six-vertex network: residual graph before the third augmentation, with its path, and the
final flow with the minimum cut (computed). Used by algorithms-and-data-structures/graph-algorithms/maximum-flow."""
from collections import deque
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

CAP = {("s", "a"): 4, ("s", "b"): 3, ("a", "c"): 3, ("a", "d"): 2, ("b", "c"): 3, ("c", "t"): 3, ("d", "t"): 4}
V = "sabcdt"
POS = {"s": (40, 150), "a": (130, 70), "b": (130, 230), "c": (240, 230), "d": (240, 70), "t": (325, 150)}


def bfs(res):
    parent, q = {"s": None}, deque("s")
    while q:
        u = q.popleft()
        for v in V:
            if v not in parent and res.get((u, v), 0) > 0:
                parent[v] = u
                q.append(v)
    return parent


res = dict(CAP)
snaps = []
while True:
    parent = bfs(res)
    if "t" not in parent:
        break
    path, v = [], "t"
    while parent[v]:
        path.append((parent[v], v))
        v = parent[v]
    snaps.append((dict(res), path))
    k = min(res[e] for e in path)
    for u, v in path:
        res[u, v] -= k
        res[v, u] = res.get((v, u), 0) + k
reach = set(parent)

d = Diagram(780, 320)
P = lambda v, dx: (POS[v][0] + dx, POS[v][1])
before, path = snaps[2]
d.text(190, 18, "residual network before the third path", size=14, bold=True)
for (u, v), r in before.items():
    if r == 0:
        continue
    twin = before.get((v, u), 0) > 0
    on = (u, v) in path
    d.edge(P(u, 8), P(v, 8), r, arrow=True, bend=11 if twin else 0, lw=3 if on else 1.4,
           color=RED if on else GREY, size=14, gap=15)
for v in V:
    d.node(*P(v, 8), v, fill="#ffffff", bold=True, size=15)
d.text(190, 298, "thick: s, b, c, a, d, t, bottleneck 1", size=13, color=RED)

d.text(590, 18, "final flow / capacity and minimum cut", size=14, bold=True)
for (u, v), c in CAP.items():
    cut = u in reach and v not in reach
    d.edge(P(u, 408), P(v, 408), f"{c - res[u, v]}/{c}", arrow=True, lw=3 if cut else 1.4,
           color=RED if cut else INK, size=14, gap=20 if (u, v) not in (("a", "d"), ("b", "c")) else 13)
for v in V:
    d.node(*P(v, 408), v, fill=PALE["blue"] if v in reach else "#ffffff", bold=True, size=15)
d.text(590, 298, f"shaded: reachable from s; thick: cut edges, {sum(c for (u, v), c in CAP.items() if u in reach and v not in reach)} in all",
       size=13)
d.save(__file__)
