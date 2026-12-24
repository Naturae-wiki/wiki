"""A directed graph with its strongly connected components and finishing order, and its condensation.

Used by algorithms-and-data-structures/graph-algorithms/strongly-connected-components.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, BLUE, RED, GREY, PALE

adj = {"A": "B", "B": "CD", "C": "A", "D": "E", "E": "F", "F": "DI", "G": "FH", "H": "GI", "I": ""}
pos = {"A": (80, 60), "C": (80, 170), "B": (180, 115), "D": (330, 115), "E": (430, 60), "F": (430, 170),
       "G": (330, 275), "H": (430, 275), "I": (580, 220)}
num_at = {"A": (-28, 0), "C": (-28, 0), "B": (0, -29), "D": (0, -29), "E": (28, 0), "F": (28, -8),
          "G": (-28, 0), "H": (0, 28), "I": (28, 0)}

done, seen = [], set()
def visit(g, v, out):
    seen.add(v)
    for u in g[v]:
        if u not in seen:
            visit(g, u, out)
    out.append(v)
for v in adj:
    if v not in seen:
        visit(adj, v, done)
f = {v: i + 1 for i, v in enumerate(done)}
back = {v: [u for u in adj if v in adj[u]] for v in adj}
seen.clear()
comps = []
for v in reversed(done):
    if v not in seen:
        comps.append([])
        visit(back, v, comps[-1])

d = Diagram(660, 480)
fills = [PALE["ochre"], PALE["blue"], PALE["green"], PALE["red"]]
frames = {"ABC": (30, 22, 190, 186), "DEF": (290, 22, 188, 186), "GH": (280, 238, 190, 82), "I": (546, 186, 84, 68)}
of = {}
for c, fill in zip(comps, fills):
    name = "".join(sorted(c))
    d.box(*frames[name], stroke=GREY, r=14, dash="6 4")
    for v in c:
        of[v] = name
        d.node(*pos[v], v, fill=fill, bold=True)
        d.text(pos[v][0] + num_at[v][0], pos[v][1] + num_at[v][1], f[v], size=13, color=RED)
for v in adj:
    for u in adj[v]:
        d.edge(pos[v], pos[u], arrow=True, bend=7 if v in adj[u] else 0,
               lw=1.5 if of[v] == of[u] else 2.4)

cpos = {"GH": (110, 420), "ABC": (110, 360), "DEF": (330, 390), "I": (550, 390)}
size = {"GH": 86, "ABC": 86, "DEF": 86, "I": 60}
cond = sorted({(of[v], of[u]) for v in adj for u in adj[v] if of[v] != of[u]})
best = {n: max(f[v] for v in n) for n in cpos}
for a, b in cond:
    assert best[a] > best[b]
    (xa, ya), (xb, yb) = cpos[a], cpos[b]
    p, q = (xa + size[a] / 2, ya), (xb - size[b] / 2, yb)
    if (a, b) == ("GH", "I"):
        d.line([(xa, ya + 17), (xa, 458), (550, 458), (550, yb + 18)], arrow=True, lw=2)
    elif a == "GH" or a == "ABC":
        d.line([p, (q[0], q[1] + (7 if a == "GH" else -7))], arrow=True, lw=2)
    else:
        d.line([p, q], arrow=True, lw=2)
for c, fill in zip(comps, fills):
    n = "".join(sorted(c))
    x, y = cpos[n]
    d.box(x - size[n] / 2, y - 17, size[n], 34, ", ".join(n), fill=fill, r=12, bold=True, stroke=INK)
    d.text(x - size[n] / 2 - 14 if x < 200 else x, y if x < 200 else y - 30, best[n], size=13, color=RED)
print(cond, best)
d.save(__file__)
