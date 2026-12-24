"""The same tree on seven vertices, unrooted and hung from vertex 1.
Used by discrete-mathematics/graph-theory/trees."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

E = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (5, 7)]
adj = {v: [b for a, b in E if a == v] + [a for a, b in E if b == v] for v in range(1, 8)}
depth, todo = {1: 0}, [1]
for v in todo:
    for u in adj[v]:
        if u not in depth:
            depth[u] = depth[v] + 1
            todo.append(u)
free = {4: (40, 90), 2: (105, 130), 1: (175, 95), 3: (245, 130), 6: (245, 215), 5: (105, 215), 7: (175, 240)}
x = {1: 470, 2: 410, 3: 540, 4: 360, 5: 455, 6: 540, 7: 455}
rooted = {v: (x[v], 65 + 65 * depth[v]) for v in x}
d = Diagram(680, 300)
d.text(145, 22, "a tree", bold=True)
d.text(460, 22, "the same tree rooted at 1", bold=True)
for pos in (free, rooted):
    for a, b in E:
        d.edge(pos[a], pos[b])
    for v, (px, py) in pos.items():
        d.node(px, py, v, fill=PALE["green"] if len(adj[v]) == 1 else "#ffffff")
for k in range(max(depth.values()) + 1):
    d.text(590, 65 + 65 * k, f"depth {k}", anchor="start", color=GREY)
d.save(__file__)
