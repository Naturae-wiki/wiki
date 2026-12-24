"""An NFA for "the second letter from the end is a" and the DFA that the subset construction makes
from it (transitions computed here). Used by theory-of-computation/automata-and-languages/finite-automata."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

nfa = {(0, "a"): {0, 1}, (0, "b"): {0}, (1, "a"): {2}, (1, "b"): {2}}
delta, todo = {}, [frozenset({0})]
while todo:
    S = todo.pop()
    if S in delta:
        continue
    delta[S] = {c: frozenset().union(*(nfa.get((q, c), set()) for q in S)) for c in "ab"}
    todo += delta[S].values()

d = Diagram(720, 372)
d.text(20, 20, "(a) NFA with 3 states", anchor="start", bold=True)
P = [(60, 190), (165, 190), (270, 190)]
d.line([(14, 190), (42, 190)], arrow=True)
d.loop(*P[0], "a, b")
d.edge(P[0], P[1], "a", arrow=True)
d.edge(P[1], P[2], "a, b", arrow=True)
for q, p in enumerate(P):
    d.node(*p, q, double=q == 2)
d.text(20, 252, "On a, state 0 may stay", size=13, anchor="start")
d.text(20, 270, "or move to 1: a guess.", size=13, anchor="start")

d.text(350, 20, "(b) DFA of the reachable sets", anchor="start", bold=True)
F = frozenset
Q = {F({0}): (415, 190), F({0, 1}): (535, 80), F({0, 1, 2}): (650, 190), F({0, 2}): (535, 300)}
assert set(Q) == set(delta)
d.line([(355, 190), (387, 190)], arrow=True)
for S, row in delta.items():
    for c, T in row.items():
        if S == T:
            d.loop(*Q[S], c, r=28)
        else:
            d.edge(Q[S], Q[T], c, r=28, arrow=True, bend=12 if S in delta[T].values() else 0)
for S, p in Q.items():
    d.node(*p, "{" + ",".join(map(str, sorted(S))) + "}", r=28, double=2 in S, size=12)
d.text(535, 356, "double ring: contains state 2, accepting", size=13)
d.save(__file__)
print({tuple(S): {c: tuple(T) for c, T in r.items()} for S, r in delta.items()})
