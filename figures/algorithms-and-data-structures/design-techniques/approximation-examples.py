"""Two approximation algorithms on instances where their bounds are attained: the matching
algorithm for vertex cover against an optimum found by exhaustive search, and list scheduling
on 3 machines against an optimal schedule, also found by search. Used by
algorithms-and-data-structures/design-techniques/approximation-algorithms."""
import sys
from itertools import combinations, product
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, RED, PALE

edges = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (2, 5)]
pos = {1: (0, 0), 2: (90, 0), 3: (180, 0), 4: (180, 90), 5: (90, 90), 6: (0, 90)}
cover, chosen = set(), []
for e in edges:
    if not cover & set(e):
        cover |= set(e)
        chosen.append(e)
best = next(set(c) for k in range(7) for c in combinations(pos, k) if all(set(c) & set(e) for e in edges))
print(cover, chosen, best)

d = Diagram(760, 380)
d.text(20, 18, "(a) Vertex cover", size=15, bold=True, anchor="start")
for x0, title, cov, thick in ((60, "algorithm: 6 vertices", cover, chosen), (440, "optimum: 3 vertices", best, [])):
    P = {v: (x0 + x, 82 + y) for v, (x, y) in pos.items()}
    d.text(x0 + 90, 46, title, size=14)
    for e in edges:
        d.edge(P[e[0]], P[e[1]], lw=5 if e in thick else 1.5, color=RED if e in thick else INK)
    for v, (x, y) in P.items():
        d.node(x, y, v, fill=PALE["blue"] if v in cov else "#ffffff", lw=3 if v in cov else 1.2, bold=v in cov)

jobs, m = [1, 1, 1, 1, 1, 1, 3], 3
load, listed = [0] * m, [[] for _ in range(m)]
for p in jobs:
    i = load.index(min(load))
    listed[i].append((load[i], p))
    load[i] += p
span = lambda a: max(sum(p for p, i in zip(jobs, a) if i == k) for k in range(m))
opt = min(product(range(m), repeat=len(jobs)), key=span)
print(load, span(opt))
ideal = [[] for _ in range(m)]
for p, i in zip(jobs, opt):
    ideal[i].append((sum(q for _, q in ideal[i]), p))
d.text(20, 222, "(b) Scheduling on 3 machines", size=15, bold=True, anchor="start")
for x0, title, plan in ((60, f"list order: finishes at {max(load)}", listed), (440, f"optimum: finishes at {span(opt)}", ideal)):
    d.text(x0 + 100, 250, title, size=14)
    for k, row in enumerate(plan):
        d.text(x0 - 12, 282 + 26 * k, f"M{k + 1}", size=13, anchor="end")
        for s, p in row:
            d.box(x0 + 46 * s, 270 + 26 * k, 46 * p, 24, p, fill=PALE["ochre"] if p == 3 else PALE["grey"], size=13)
    for t in range(6):
        d.text(x0 + 46 * t, 362, t, size=12, color=GREY)
    d.line([(x0, 350), (x0 + 230, 350)], color=GREY, lw=1)
d.save(__file__)
