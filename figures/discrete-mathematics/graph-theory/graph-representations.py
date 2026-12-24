"""One graph drawn, as an adjacency matrix and as adjacency lists.
Used by discrete-mathematics/graph-theory/graphs."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

E = [(1, 2), (1, 3), (2, 3), (3, 4), (5, 6)]
pos = {1: (45, 80), 2: (45, 200), 3: (130, 140), 4: (215, 140), 5: (165, 230), 6: (235, 230)}
adj = {v: sorted([b for a, b in E if a == v] + [a for a, b in E if b == v]) for v in pos}
d = Diagram(700, 290)
d.text(135, 25, "drawing", bold=True)
for a, b in E:
    d.edge(pos[a], pos[b])
for v, (x, y) in pos.items():
    d.node(x, y, v, fill=PALE["blue"])
d.text(410, 25, "adjacency matrix", bold=True)
for i in range(1, 7):
    d.text(330 + (i - 1) * 32, 57, i, color=GREY)
    d.text(300, 87 + (i - 1) * 32, i, color=GREY)
    row = [int(j in adj[i]) for j in range(1, 7)]
    d.cells(314, 71 + (i - 1) * 32, row, w=32, h=32, fills={k: PALE["ochre"] for k, v in enumerate(row) if v})
d.text(605, 25, "adjacency lists", bold=True)
for i in range(1, 7):
    y = 71 + (i - 1) * 32
    d.text(560, y + 16, f"{i}:", color=GREY)
    d.cells(580, y + 2, adj[i], w=28, h=28, fills={k: PALE["ochre"] for k in range(3)})
d.save(__file__)
