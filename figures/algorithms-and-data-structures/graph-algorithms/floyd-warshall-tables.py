"""Floyd-Warshall on four vertices: the graph and the distance table after each phase, computed here.

Used by algorithms-and-data-structures/graph-algorithms/floyd-warshall-algorithm.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, PALE

INF = float("inf")
w = {(1, 2): 3, (1, 4): 7, (2, 3): -2, (2, 4): 5, (3, 1): 6, (3, 4): 1, (4, 1): 2}
V = range(1, 5)
D = {(i, j): 0 if i == j else w.get((i, j), INF) for i in V for j in V}
tables = [dict(D)]
for k in V:
    for i in V:
        for j in V:
            D[i, j] = min(D[i, j], D[i, k] + D[k, j])
    tables.append(dict(D))

def show(x):
    return "∞" if x == INF else str(x).replace("-", "−")

d = Diagram(720, 476)
pos = {1: (50, 60), 2: (190, 60), 3: (190, 190), 4: (50, 190)}
for (i, j), x in w.items():
    if (i, j) in ((1, 2), (2, 3), (3, 4)):
        d.edge(pos[i], pos[j], show(x), arrow=True, size=15)
    elif (i, j) in ((1, 4), (4, 1)):
        d.edge(pos[i], pos[j], show(x), arrow=True, bend=9, size=15, gap=11)
    else:                                   # the two diagonals cross: label near the start
        d.edge(pos[i], pos[j], arrow=True)
        (a, b), (c, e) = pos[i], pos[j]
        d.text(a + 0.27 * (c - a) + (13 if i == 2 else 12), b + 0.27 * (e - b) + (10 if i == 2 else -10),
               show(x), size=15)
for v, p in pos.items():
    d.node(*p, v, bold=True)

C, R = 40, 34
corner = [(300, 60), (530, 60), (70, 310), (300, 310), (530, 310)]
names = ["start: edges only"] + [f"phase {k}: via " + ("1" if k == 1 else f"1 to {k}") for k in V]
for k, (t, (x, y)) in enumerate(zip(tables, corner)):
    d.text(x + 2 * C, y - 40, names[k], size=14, bold=True)
    for a in V:
        d.text(x + (a - 0.5) * C, y - 13, a, size=13, color=GREY)
        d.text(x - 13, y + (a - 0.5) * R, a, size=13, color=GREY)
    for i in V:
        for j in V:
            new = k > 0 and t[i, j] != tables[k - 1][i, j]
            if k and (i == k or j == k):
                assert not new
            fill = PALE["ochre"] if new else PALE["grey"] if k and k in (i, j) else "#ffffff"
            d.box(x + (j - 1) * C, y + (i - 1) * R, C, R, show(t[i, j]), fill=fill, bold=new, size=15)
d.save(__file__)
