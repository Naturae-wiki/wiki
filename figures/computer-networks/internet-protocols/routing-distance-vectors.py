"""Five routers with link costs, the least-cost paths from A (thick), and the distances held by A after each
exchange of distance vectors, computed here. Used by computer-networks/internet-protocols/routing."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, PALE

INF = float("inf")
links = {"AB": 2, "AC": 5, "BC": 1, "BD": 6, "CD": 2, "DE": 1}
cost = {x: {} for x in "ABCDE"}
for (x, y), c in links.items():
    cost[x][y] = cost[y][x] = c
D = {x: {y: 0 if x == y else cost[x].get(y, INF) for y in "ABCDE"} for x in "ABCDE"}
hop = {y: y if y in cost["A"] else "" for y in "ABCDE"}
rows = [(dict(D["A"]), dict(hop))]
for _ in range(3):
    for y in "BCDE":
        hop[y] = min(cost["A"], key=lambda v: cost["A"][v] + D[v][y])
    D = {x: {y: 0 if x == y else min(c + D[v][y] for v, c in cost[x].items()) for y in "ABCDE"} for x in "ABCDE"}
    rows.append((dict(D["A"]), dict(hop)))
best = D["A"]

d = Diagram(720, 290)
pos = {"A": (40, 130), "B": (130, 50), "C": (130, 210), "D": (240, 130), "E": (320, 130)}
for (x, y), c in links.items():
    tree = abs(best[x] - best[y]) == c
    d.edge(pos[x], pos[y], c, color=RED if tree else INK, lw=3.5 if tree else 1.5,
           dash=None if tree else "6 4", size=15)
for v, (x, y) in pos.items():
    d.node(x, y, v, fill=PALE["ochre"] if v == "A" else "#ffffff", bold=True)
d.text(180, 265, "thick: least-cost paths from A", size=13)

X, Y, W, H = 470, 60, 58, 40
d.text(X + 2 * W, 14, "what A knows: cost (next hop)", bold=True)
for j, y in enumerate("BCDE"):
    d.text(X + j * W + W / 2, Y - 16, f"to {y}", bold=True, size=13)
prev = None
for i, (dist, h) in enumerate(rows):
    d.text(X - 10, Y + i * H + H / 2, "at the start" if i == 0 else f"exchange {i}", anchor="end", size=13)
    for j, y in enumerate("BCDE"):
        new = prev is not None and prev[y] != dist[y]
        d.box(X + j * W, Y + i * H, W, H, "∞" if dist[y] == INF else f"{dist[y]} ({h[y]})", size=14,
              fill=PALE["ochre"] if new else "#ffffff", bold=new)
    prev = dist
d.text(X + 2 * W, Y + 4 * H + 22, "shaded and bold: changed by this exchange", size=12)
d.save(__file__)
