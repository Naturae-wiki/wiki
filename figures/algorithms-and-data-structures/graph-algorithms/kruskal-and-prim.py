"""Kruskal's and Prim's algorithms after three edges, and the final minimum spanning tree, computed here.

Used by algorithms-and-data-structures/graph-algorithms/minimum-spanning-trees.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, BLUE, RED, GREY, PALE

E = {"AB": 4, "AC": 3, "BC": 2, "BD": 6, "CD": 7, "CE": 8, "DE": 5, "DF": 9, "EF": 10}
pos = {"A": (24, 130), "B": (90, 70), "C": (90, 190), "D": (180, 70), "E": (180, 190), "F": (246, 130)}

def trees(chosen):
    comp = {v: v for v in pos}
    for a, b in chosen:
        old, new = comp[a], comp[b]
        comp = {v: new if c == old else c for v, c in comp.items()}
    return comp

kruskal = []
for e in sorted(E, key=E.get):
    comp = trees(kruskal)
    if comp[e[0]] != comp[e[1]]:
        kruskal.append(e)
prim, inside = [], {"A"}
while len(inside) < 6:
    e = min((e for e in E if (e[0] in inside) != (e[1] in inside)), key=E.get)
    prim.append(e)
    inside |= set(e)
assert set(kruskal) == set(prim)

d = Diagram(900, 230)
def panel(x0, title, chosen, nxt):
    P = {v: (x + x0, y) for v, (x, y) in pos.items()}
    d.text(x0 + 135, 22, title, size=15, bold=True)
    comp = trees(chosen)
    groups = {}
    for v in pos:
        groups.setdefault(comp[v], []).append(v)
    shade = {}
    big = [g for g in groups.values() if len(g) > 1]
    for g, f in zip(big, [PALE["blue"], PALE["ochre"]]):
        shade.update({v: f for v in g})
    for e, w in E.items():
        on, new = e in chosen, e == nxt
        side = 1 if e in ("AB", "BD", "DF", "DE") else -1
        a, b = (e[0], e[1])
        style = dict(lw=4, color=BLUE) if on else dict(lw=3, color=RED, dash="7 4") if new else dict(lw=1.2, color=GREY)
        if e == "CD":
            d.edge(P[a], P[b], **style)
            d.text(P[a][0] + 34, P[a][1] - 68, w, size=14, color=INK)
        else:
            d.edge(P[a], P[b], **style)
            (xa, ya), (xb, yb) = P[a], P[b]
            L = ((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5
            nx, ny = (yb - ya) / L * side, -(xb - xa) / L * side
            d.text((xa + xb) / 2 + 13 * nx, (ya + yb) / 2 + 13 * ny, w, size=14, bold=on or new)
    for v, p in P.items():
        d.node(*p, v, fill=shade.get(v, "#ffffff"), bold=True)

panel(10, "Kruskal, after three edges", kruskal[:3], kruskal[3])
panel(315, "Prim from A, after three edges", prim[:3], prim[3])
panel(620, "minimum spanning tree, weight 25", kruskal, None)
assert sum(E[e] for e in kruskal) == 25
d.save(__file__)
