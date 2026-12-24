"""All strings over {a, b} up to length 3 as a tree, marking the members of {a, ab}*, computed by
concatenating blocks. Used by theory-of-computation/automata-and-languages/formal-languages."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
from itertools import product

star = {""}
for _ in range(3):
    star |= {u + v for u in star for v in ("a", "ab") if len(u + v) <= 3}
d = Diagram(740, 350)
pos = {}
for n in range(4):
    for i, t in enumerate(product("ab", repeat=n)):
        pos["".join(t)] = (70 + 600 * (i + .5) / 2 ** n + 20, 40 + 84 * n)
for s, p in pos.items():
    if s:
        q = pos[s[:-1]]
        d.edge(q, p, r=22, arrow=True)
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        L = -1 if s[-1] == "a" else 1
        d.text(mx + L * 11, my - 7, s[-1], size=13, color=BLUE)
    d.node(*p, s or "ε", r=22, double=s in star, fill=PALE["ochre"] if s in star else "#ffffff",
           stroke=RED if s in star else INK, size=14)
for n in range(4):
    k = sum(len(s) == n for s in star)
    d.text(12, 40 + 84 * n, f"length {n}", size=13, anchor="start")
d.text(370, 336, "Double ring: strings that can be cut into blocks a and ab", size=13, color=RED)
d.save(__file__)
print(sorted(star, key=lambda s: (len(s), s)))
