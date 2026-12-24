"""PageRank of a four-page graph and the convergence of power iteration.

Used by content/algorithms-and-data-structures/graph-algorithms/pagerank.md
"""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

links, damp = {"A": "BC", "B": "C", "C": "A", "D": "C"}, 0.85


def step(r):
    new = dict.fromkeys(r, (1 - damp) / len(r))
    for u, targets in links.items():
        for v in targets:
            new[v] += damp * r[u] / len(targets)
    return new


runs = [dict.fromkeys(links, 0.25)]
for _ in range(200):
    runs.append(step(runs[-1]))
limit = runs[-1]
err = [sum(abs(r[v] - limit[v]) for v in r) for r in runs[:21]]

d = Diagram(780, 340)
pos = {"A": (75, 90), "B": (75, 260), "C": (240, 90), "D": (240, 260)}
rad = {v: 62 * math.sqrt(limit[v]) for v in links}


def arrow(u, v, off=0):
    (x0, y0), (x1, y1) = pos[u], pos[v]
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    a = math.sqrt(rad[u] ** 2 - off ** 2)
    b = math.sqrt(rad[v] ** 2 - off ** 2) + 2
    d.line([(x0 + a * ux + off * uy, y0 + a * uy - off * ux),
            (x1 - b * ux + off * uy, y1 - b * uy - off * ux)], arrow=True)


for u, targets in links.items():
    for v in targets:
        arrow(u, v, 10 if {u, v} == {"A", "C"} else 0)
for v, (x, y) in pos.items():
    d.node(x, y, v, r=round(rad[v], 1), fill=PALE["blue"], bold=True)
    top = v in "AC"
    d.text(x, y - rad[v] - 13 if top else y + rad[v] + 14, f"{limit[v]:.4f}", size=13)

lo = -6
at = d.axes(400, 285, 340, 245, [(k / 20, k) for k in range(0, 21, 5)],
            [((e - lo) / -lo, "1" if e == 0 else f"1e{e}") for e in range(lo, 1)], "step k")
d.text(570, 22, "distance from the limit", bold=True)
at2 = lambda k, e: at(k / 20, (math.log10(e) - lo) / -lo)
d.line([at2(k, err[0] * damp ** k) for k in range(21)], color=RED, dash="6 4", lw=2)
for k, e in enumerate(err):
    d.node(*at2(k, e), r=3.5, fill=BLUE, stroke=BLUE)
x, y = at2(12, err[0] * damp ** 12)
d.text(x + 45, y - 24, "bound, factor 0.85 per step", color=RED, size=13)
x, y = at2(9, err[9])
d.text(x - 14, y + 22, "computed", color=BLUE, size=13, anchor="end")
d.save(__file__)
