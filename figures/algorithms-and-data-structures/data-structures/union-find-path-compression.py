"""The union-find tree of the worked example before and after find(7) with path compression, with the
parent array. Used by algorithms-and-data-structures/data-structures/union-find."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, GREY, PALE

UNIONS = [(0, 1), (2, 3), (4, 5), (6, 7), (0, 2), (4, 6), (0, 4)]
parent, rank = list(range(8)), [0] * 8


def find(x):
    path = [x]
    while parent[path[-1]] != path[-1]:
        path.append(parent[path[-1]])
    for y in path:
        parent[y] = path[-1]
    return path


def draw(d, x0, title, hot, thick):
    kids = {v: [c for c in range(8) if parent[c] == v and c != v] for v in range(8)}
    size = lambda v: 1 + sum(size(c) for c in kids[v])
    x, leaf = {}, [0]

    def place(v):
        if not kids[v]:
            x[v] = x0 + 25 + 58 * leaf[0]
            leaf[0] += 1
            return
        for c in sorted(kids[v], key=size):
            place(c)
        x[v] = sum(x[c] for c in kids[v]) / len(kids[v])
    place(0)

    def go(v, depth):
        for c in kids[v]:
            on = (c, v) in thick
            d.edge((x[c], 122 + 64 * depth), (x[v], 58 + 64 * depth), r=17, arrow=True, lw=3 if on else 1.5)
            go(c, depth + 1)
        d.node(x[v], 58 + 64 * depth, v, r=17, fill=PALE["blue"] if v in hot else "#ffffff",
               lw=3 if v in hot else 1.5)
    go(0, 0)
    d.text(x0, 20, title, size=15, anchor="start", bold=True)
    d.text(x0 + 52, 312, "element", size=13, anchor="end", color=GREY)
    d.text(x0 + 52, 340, "parent", size=13, anchor="end")
    for i in range(8):
        d.text(x0 + 75 + 30 * i, 312, i, size=13, color=GREY)
    d.cells(x0 + 60, 325, parent, w=30, h=30, fills={i: PALE["blue"] for i in hot if i != 0})


for a, b in UNIONS:
    a, b = find(a)[-1], find(b)[-1]
    if rank[a] < rank[b]:
        a, b = b, a
    parent[b] = a
    rank[a] += rank[a] == rank[b]
d = Diagram(760, 372)
draw(d, 10, "(a) After seven unions", {7, 6, 4, 0}, {(7, 6), (6, 4), (4, 0)})
print(parent, rank)
path = find(7)
draw(d, 340, "(b) After find(7)", set(path), {(7, 0), (6, 0), (4, 0)})
print(path, parent)
d.save(__file__)
