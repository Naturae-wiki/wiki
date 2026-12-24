"""Order in which Dijkstra's algorithm and A* with the Manhattan estimate settle the cells of a
small grid, computed by running the search of the page, with the path found.
Used by algorithms-and-data-structures/graph-algorithms/a-star-search."""
import heapq
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, RED, PALE

rows = ["........", ".....#..", ".S...#G.", "...###..", "........"]
cells = {(r, c): x for r, row in enumerate(rows) for c, x in enumerate(row) if x != "#"}
S, G = (next(p for p, x in cells.items() if x == k) for k in "SG")
steps = ((0, 1), (1, 0), (0, -1), (-1, 0))
graph = {(r, c): {(r + a, c + b): 1 for a, b in steps if (r + a, c + b) in cells} for r, c in cells}


def a_star(h):
    g, parent, queue, order = {S: 0}, {S: None}, [(h(S), h(S), S)], []
    while queue:
        f, _, v = heapq.heappop(queue)
        if f > g[v] + h(v):
            continue
        order.append(v)
        if v == G:
            break
        for u, w in graph[v].items():
            if u not in g or g[v] + w < g[u]:
                g[u], parent[u] = g[v] + w, v
                heapq.heappush(queue, (g[u] + h(u), h(u), u))
    path = [G]
    while parent[path[-1]]:
        path.append(parent[path[-1]])
    return g, order, path


d = Diagram(760, 290)
manhattan = lambda v: abs(v[0] - G[0]) + abs(v[1] - G[1])
for k, (name, h) in enumerate([("Dijkstra (estimate 0)", lambda v: 0), ("A* (Manhattan estimate)", manhattan)]):
    g, order, path = a_star(h)
    print(name, g[G], len(order), len(cells),
          sum(g.get(v, 99) + h(v) < g[G] for v in order), sum(g[v] + h(v) == g[G] for v in order))
    X, Y, W = 20 + 380 * k, 44, 42
    d.text(X + 4 * W, 18, f"{name}: {len(order)} cells settled", size=15, bold=True)
    for r, row in enumerate(rows):
        for c, x in enumerate(row):
            v = (r, c)
            fill = "#55504b" if x == "#" else PALE["blue"] if v in order else "#ffffff"
            d.box(X + c * W, Y + r * W, W, W, fill=fill, stroke=GREY, lw=1)
            if v in order:
                d.text(X + (c + .5) * W, Y + r * W + (29 if v in (S, G) else 21), order.index(v) + 1, size=13)
            if v in (S, G):
                d.text(X + (c + .5) * W, Y + r * W + 13, "S" if v == S else "G", size=14, bold=True, color=RED)
    for v in path:
        d.box(X + v[1] * W + 3, Y + v[0] * W + 3, W - 6, W - 6, stroke=RED, lw=2.5)
d.text(380, 274, "Number: order of settling.   Thick frame: the path found, of length 9.   Dark: wall.", size=13)
d.save(__file__)
