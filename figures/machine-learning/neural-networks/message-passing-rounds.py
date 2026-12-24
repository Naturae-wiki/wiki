"""Four-vertex graph after 0, 1, 2 and 10 rounds of h <- h/2 + (mean of neighbours)/2.
Used by machine-learning/neural-networks/graph-neural-networks."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram

nbrs = {1: [2, 3], 2: [1, 3], 3: [1, 2, 4], 4: [3]}
h = {1: 12.0, 2: 0.0, 3: 0.0, 4: 0.0}
d = Diagram(760, 300)
pos = {1: (45, 80), 2: (145, 80), 3: (95, 155), 4: (95, 235)}
panel = 0
for t in range(11):
    if t in (0, 1, 2, 10):
        x0 = 190 * panel
        P = {v: (x + x0, y) for v, (x, y) in pos.items()}
        d.text(x0 + 95, 24, "start" if t == 0 else f"round {t}", bold=True)
        for a, b in ((1, 2), (2, 3), (1, 3), (3, 4)):
            d.edge(P[a], P[b], r=24)
        for v in P:
            k = int(255 - 90 * h[v] / 12)
            d.node(*P[v], f"{h[v]:.2f}".rstrip("0").rstrip("."), r=24, fill=f"#{k:02x}{min(255, k + 12):02x}ff" if h[v] else "#ffffff", size=13)
            d.text(P[v][0] + (32 if v > 2 else 0), P[v][1] - (0 if v > 2 else 34), v, size=12, italic=True)
        panel += 1
    h = {v: h[v] / 2 + sum(h[u] for u in nbrs[v]) / len(nbrs[v]) / 2 for v in h}
d.text(380, 285, "inside: value of the vertex;  italic: its number", size=13)
d.save(__file__)
