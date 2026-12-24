"""Six exams, an edge for each pair with a common student, coloured greedily in alphabetical order.
Used by discrete-mathematics/graph-theory/graph-colouring."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

E = [tuple(e) for e in "AB AC BC BD CD DE EF AF".split()]
pos = {"A": (70, 60), "B": (200, 60), "C": (135, 150), "D": (270, 150), "E": (270, 245), "F": (70, 245)}
adj = {v: [b if a == v else a for a, b in E if v in (a, b)] for v in pos}
FILL = {1: PALE["blue"], 2: PALE["ochre"], 3: PALE["green"]}
col = {}
for v in sorted(pos):
    used = {col[u] for u in adj[v] if u in col}
    col[v] = next(c for c in range(1, 7) if c not in used)
d = Diagram(600, 290)
for a, b in E:
    d.edge(pos[a], pos[b], r=24)
for v, (x, y) in pos.items():
    d.node(x, y, f"{v}: {col[v]}", r=24, fill=FILL[col[v]])
for c in (1, 2, 3):
    y = 45 + 75 * (c - 1)
    d.text(380, y + 24, f"slot {c}", bold=True)
    d.cells(420, y, [v for v in sorted(col) if col[v] == c], w=60, h=48, fills={0: FILL[c], 1: FILL[c]}, size=16)
d.save(__file__)
