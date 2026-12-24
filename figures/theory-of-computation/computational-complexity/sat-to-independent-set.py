"""The graph built from a formula with three clauses of three literals: a triangle for each
clause and dashed edges between opposite literals, with an independent set of three vertices
found by exhaustive search and the assignment it gives. Used by
theory-of-computation/computational-complexity/np-completeness."""
import sys
from itertools import combinations
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, RED, PALE

clauses = [("x", "y", "z"), ("¬x", "¬y", "z"), ("¬x", "y", "¬z")]
opposite = lambda a, b: a == "¬" + b or b == "¬" + a
V = [(i, a) for i, c in enumerate(clauses) for a in c]
E = {(u, v) for u, v in combinations(V, 2) if u[0] == v[0] or opposite(u[1], v[1])}
sets = [s for s in combinations(V, 3) if not any(e in E for e in combinations(s, 2))]
want = {(0, "y"), (1, "z"), (2, "y")}
best = next(set(s) for s in sets if set(s) == want)
print(len(V), len(E), len(sets), best)

pos = {(0, "y"): (270, 75), (0, "z"): (410, 75), (0, "x"): (340, 165),
       (1, "¬y"): (110, 240), (1, "¬x"): (210, 240), (1, "z"): (160, 360),
       (2, "¬x"): (470, 240), (2, "¬z"): (570, 240), (2, "y"): (520, 360)}
d = Diagram(680, 420)
for u, v in E:
    same = u[0] == v[0]
    d.edge(pos[u], pos[v], r=20, lw=2.5 if same else 1.5, color=INK if same else RED, dash=None if same else "6 4")
for v, p in pos.items():
    d.node(*p, v[1], r=20, fill=PALE["blue"] if v in best else "#ffffff", lw=4 if v in best else 1.5,
           bold=v in best, size=15)
d.text(340, 30, "clause 1:  x or y or z", size=14)
d.text(160, 402, "clause 2:  ¬x or ¬y or z", size=14)
d.text(520, 402, "clause 3:  ¬x or y or ¬z", size=14)
d.save(__file__)
