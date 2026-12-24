"""Automaton for strings containing aaa before and after merging equivalent states (classes computed
by refinement). Used by theory-of-computation/automata-and-languages/minimisation-of-finite-automata."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, PALE

delta = {"A": "BC", "B": "DC", "C": "BA", "D": "EA", "E": "FE", "F": "EF"}
cls = {q: int(q in "EF") for q in delta}
while True:
    sig = {q: (cls[q],) + tuple(cls[r] for r in delta[q]) for q in delta}
    ids = {s: i for i, s in enumerate(dict.fromkeys(sig.values()))}
    if len(ids) == len(set(cls.values())):
        break
    cls = {q: ids[sig[q]] for q in delta}
groups = {}
for q in delta:
    groups.setdefault(cls[q], []).append(q)

d = Diagram(820, 330)
d.text(190, 20, "Before: 6 states", bold=True)
d.text(620, 20, "After: 4 states", bold=True)
P = {"A": (60, 100), "C": (60, 240), "B": (170, 170), "D": (260, 100), "E": (350, 100), "F": (350, 240)}
for g in groups.values():
    if len(g) == 2:
        x, y0, y1 = P[g[0]][0], P[g[0]][1], P[g[1]][1]
        d.box(x - 36, y0 - 56, 72, y1 - y0 + 86 + (34 if g[0] == "E" else 0), stroke=GREY, dash="5 4", r=12)
for q in "ABCD":
    d.node(*P[q], q, fill=PALE["blue"])
for q in "EF":
    d.node(*P[q], q, fill=PALE["green"], double=True)
d.edge(P["A"], P["B"], "a", arrow=True)
d.edge(P["A"], P["C"], "b", arrow=True, bend=10)
d.edge(P["C"], P["A"], "b", arrow=True, bend=10)
d.edge(P["C"], P["B"], "a", arrow=True, bend=-10)
d.edge(P["B"], P["C"], "b", arrow=True, bend=-10)
d.edge(P["B"], P["D"], "a", arrow=True, bend=-6)
d.edge(P["D"], P["A"], "b", arrow=True, bend=-14)
d.edge(P["D"], P["E"], "a", arrow=True)
d.edge(P["E"], P["F"], "a", arrow=True, bend=10)
d.edge(P["F"], P["E"], "a", arrow=True, bend=10)
d.loop(*P["E"], "")
d.text(368, 62, "b", size=13)
d.line([(362, 254), (378, 292), (322, 292), (337, 255)], arrow=True)
d.text(350, 277, "b", size=13)
d.line([(6, 100), (41, 100)], arrow=True)
X = [470, 570, 670, 770]
Y = 180
names = ["".join(groups[cls[q]]) for q in "ABDE"]
for i, n in enumerate(names):
    d.node(X[i], Y, n, fill=PALE["green" if n == "EF" else "blue"], double=n == "EF")
    d.text(X[i], 285, ["run 0", "run 1", "run 2", "aaa seen"][i], size=13)
for i in range(3):
    d.edge((X[i], Y), (X[i + 1], Y), "a", arrow=True)
d.edge((X[1], Y), (X[0], Y), "b", arrow=True, bend=16)
d.edge((X[2], Y), (X[0], Y), "b", arrow=True, bend=52)
d.loop(X[0], Y, "b")
d.loop(X[3], Y, "a, b")
d.line([(416, Y), (451, Y)], arrow=True)
d.save(__file__)
