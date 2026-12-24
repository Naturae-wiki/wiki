"""State elimination on the DFA for binary multiples of 3: the labels are built by the rule
R_ij | R_ik (R_kk)* R_kj. Used by theory-of-computation/automata-and-languages/regular-expressions."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

R = {("S", 0): "ε", (0, 0): "0", (0, 1): "1", (1, 0): "1", (1, 2): "0", (2, 1): "0", (2, 2): "1", (0, "F"): "ε"}
par = lambda s: f"({s})" if len(s) > 1 else s
cat = lambda *p: "".join(x for x in p if x != "ε") or "ε"

def eliminate(R, k):
    loop = par(R[k, k]) + "*" if (k, k) in R else "ε"
    N = {e: s for e, s in R.items() if k not in e}
    for (i, x), s in R.items():
        for (y, j), t in R.items():
            if x == k == y and i != k and j != k:
                new = cat(s, loop, t)
                N[i, j] = f"{N[i, j]}|{new}" if (i, j) in N else new
    return N

d = Diagram(740, 466)
def panel(ox, oy, title, R, pos):
    d.text(ox, oy, title, anchor="start", bold=True)
    pos = {q: (ox + x, oy + y) for q, (x, y) in pos.items()}
    d.line([(pos["S"][0] - 36, pos["S"][1]), (pos["S"][0] - 16, pos["S"][1])], arrow=True)
    for (i, j), s in R.items():
        if i == j:
            d.loop(*pos[i], s, r=16, size=14)
        else:
            d.edge(pos[i], pos[j], s, r=16, arrow=True, bend=11 if (j, i) in R else 0, size=14)
    for q, p in pos.items():
        d.node(*p, q, r=16, double=q == "F")

L = {"S": (40, 110), 0: (115, 110), 1: (215, 110), 2: (315, 110), "F": (115, 185)}
panel(14, 20, "(a) DFA with a new start S and end F", R, L)
R = eliminate(R, 2); print(R)
panel(390, 20, "(b) state 2 removed", R, {q: p for q, p in L.items() if q != 2})
R = eliminate(R, 1); print(R)
panel(14, 250, "(c) state 1 removed", R, {q: p for q, p in L.items() if q in ("S", 0, "F")})
R = eliminate(R, 0); print(R)
panel(390, 250, "(d) state 0 removed", R, {"S": (40, 110), "F": (300, 110)})
d.save(__file__)
