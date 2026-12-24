"""Depth-first search tree with tin and low; bridges and articulation points marked.

Used by content/algorithms-and-data-structures/graph-algorithms/bridges-and-articulation-points.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

edges = ["AB", "AC", "BC", "BD", "DE", "DF", "EF", "EG"]
adj = {v: sorted((set(e) - {v}).pop() for e in edges if v in e) for v in "ABCDEFG"}
tin, low, parent, back = {}, {}, {}, []


def visit(v):
    tin[v] = low[v] = len(tin)
    for w in adj[v]:
        if w == parent.get(v):
            continue
        if w in tin:
            low[v] = min(low[v], tin[w])
            if tin[w] < tin[v]:
                back.append((v, w))
        else:
            parent[w] = v
            visit(w)
            low[v] = min(low[v], low[w])


visit("A")
cuts = {parent[w] for w in parent if parent[w] != "A" and low[w] >= tin[parent[w]]}
pos = {"A": (300, 45), "B": (300, 125), "C": (170, 205), "D": (430, 205),
       "E": (430, 285), "F": (300, 365), "G": (560, 365)}
d = Diagram(680, 410)
for w, v in parent.items():
    bridge = low[w] > tin[v]
    d.edge(pos[v], pos[w], lw=5 if bridge else 1.5, color=RED if bridge else INK)
    if bridge:
        mx, my = (pos[v][0] + pos[w][0]) / 2, (pos[v][1] + pos[w][1]) / 2
        d.text(mx + 16, my - 16, "bridge", color=RED, anchor="start", size=13)
for v, w in back:
    d.edge(pos[v], pos[w], bend=26, arrow=True, dash="5 4", color=BLUE)
d.text(165, 105, "back edge", color=BLUE, size=13, anchor="end")
d.text(300, 265, "back edge", color=BLUE, size=13, anchor="end")
for v, (x, y) in pos.items():
    d.node(x, y, v, double=v in cuts, fill=PALE["ochre"] if v in cuts else "#ffffff")
    left = v in "CF"
    d.text(x + (-28 if left else 28), y - (8 if v in "BDE" else 0), f"tin {tin[v]}, low {low[v]}", size=13,
           anchor="end" if left else "start")
d.save(__file__)
