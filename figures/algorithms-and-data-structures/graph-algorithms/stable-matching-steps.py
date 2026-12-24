"""The four proposals of deferred acceptance on the 3 x 3 example.

Used by content/algorithms-and-data-structures/graph-algorithms/stable-matching.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

left = {"A": "XYZ", "B": "YXZ", "C": "XZY"}
right = {"X": "BAC", "Y": "ABC", "Z": "ABC"}
free, tried, holds, steps = list(left), dict.fromkeys(left, 0), {}, []
while free:
    p = free.pop()
    r = left[p][tried[p]]
    tried[p] += 1
    old, broken = holds.get(r), None
    if old is None or right[r].index(p) < right[r].index(old):
        holds[r], broken = p, (old, r) if old else None
        if old:
            free.append(old)
    else:
        free.append(p)
        broken = (p, r)
    steps.append((p, r, broken, dict(holds)))

d = Diagram(760, 260)
for i, (p, r, broken, held) in enumerate(steps):
    x0 = 40 + 190 * i
    at = {v: (x0, 80 + 65 * j) for j, v in enumerate("ABC")}
    at |= {v: (x0 + 110, 80 + 65 * j) for j, v in enumerate("XYZ")}
    d.text(x0 + 55, 25, f"{i + 1}. {p} proposes to {r}", bold=True, size=14)
    for b, a in held.items():
        new = (a, b) == (p, r)
        d.edge(at[a], at[b], lw=4 if new else 1.8, color=BLUE if new else INK)
    if broken:
        d.edge(at[broken[0]], at[broken[1]], dash="6 5", color=RED, lw=2)
    for v, (x, y) in at.items():
        taken = v in held or v in held.values()
        d.node(x, y, v, fill=PALE["blue"] if taken else "#ffffff")
d.text(380, 246, "shaded: has a partner; white: free", size=13)
d.save(__file__)
