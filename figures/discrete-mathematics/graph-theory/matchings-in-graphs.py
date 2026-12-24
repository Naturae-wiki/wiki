"""Augmenting path and Hall violator of the worked example, for the page matchings-in-graphs."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, GREY, PALE

adj = {"a": [1, 2], "b": [1], "c": [2, 3], "d": [2]}
d = Diagram(680, 330)


def panel(x0, title, match, path=(), shade=()):
    pos = {v: (x0 + 40, 80 + 62 * i) for i, v in enumerate("abcd")}
    pos.update({j: (x0 + 220, 80 + 62 * (j - 1)) for j in range(1, 5)})
    d.text(x0 + 130, 22, title, bold=True)
    d.text(x0 + 40, 48, "people", size=13)
    d.text(x0 + 220, 48, "jobs", size=13)
    for u, vs in adj.items():
        for v in vs:
            if (u, v) in match:
                d.edge(pos[u], pos[v], lw=5, color=INK)
            elif (u, v) in path:
                d.edge(pos[u], pos[v], lw=2.5, color=RED, dash="7 5")
            else:
                d.edge(pos[u], pos[v], lw=1.3, color=GREY)
    for v, p in pos.items():
        d.node(*p, v, fill=PALE["ochre"] if v in shade else "#ffffff", lw=2.5 if v in shade else 1.5)


M = {("a", 1), ("c", 2)}
P = {("b", 1), ("a", 1), ("a", 2), ("c", 2), ("c", 3)}
panel(30, "before: 2 edges", M, P)
panel(380, "after the swap: 3 edges", M ^ P, shade=("a", "b", "d", 1, 2))
d.save(__file__)
