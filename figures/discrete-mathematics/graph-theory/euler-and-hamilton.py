"""Three small graphs that separate Eulerian from Hamiltonian; the trail in the first is computed with Hierholzer's algorithm.
Used by discrete-mathematics/graph-theory/eulerian-and-hamiltonian-paths."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE


def euler(edges, start):
    adj = {}
    for a, b in edges:
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    stack, out = [start], []
    while stack:
        v = stack[-1]
        if adj[v]:
            u = adj[v].pop(0)
            adj[u].remove(v)
            stack.append(u)
        else:
            out.append(stack.pop())
    return out[::-1]


house = {"A": (50, 240), "B": (190, 240), "C": (190, 120), "D": (50, 120), "E": (120, 45)}
hE = [tuple(e) for e in "AB AC AD BC BD CD CE DE".split()]
trail = euler(hE, "A")
print("trail", trail)
d = Diagram(720, 330)
for i, (u, v) in enumerate(zip(trail, trail[1:]), 1):
    d.edge(house[u], house[v])
    (x0, y0), (x1, y1) = house[u], house[v]
    t = 0.3 if {u, v} in ({"A", "C"}, {"B", "D"}) else 0.5
    d.node(x0 + t * (x1 - x0), y0 + t * (y1 - y0), i, r=9, stroke="none", size=13, color=RED, bold=True)
bow = {"P": (290, 90), "Q": (290, 230), "R": (360, 160), "S": (430, 90), "T": (430, 230)}
for e in ("PQ", "PR", "QR", "RS", "RT", "ST"):
    d.edge(bow[e[0]], bow[e[1]])
k4 = {"W": (530, 90), "X": (670, 90), "Y": (670, 230), "Z": (530, 230)}
for e in ("WX", "XY", "YZ", "WZ", "WY", "XZ"):
    d.edge(k4[e[0]], k4[e[1]], lw=3.5 if e in ("WX", "XY", "YZ", "WZ") else 1.5)
for pos in (house, bow, k4):
    for v, (x, y) in pos.items():
        d.node(x, y, v, r=16, fill=PALE["blue"])
for x, a, b in ((120, "Euler trail from A to B", "Hamiltonian cycle"),
                (360, "Euler circuit", "no Hamiltonian cycle"),
                (600, "no Euler trail", "Hamiltonian cycle (thick)")):
    d.text(x, 283, a)
    d.text(x, 304, b)
d.save(__file__)
