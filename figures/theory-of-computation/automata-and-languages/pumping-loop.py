"""Path of the DFA for binary multiples of 3 on the input 1001, whose repeated state gives x, y, z, and the
strings x y^i z with their values. Used by theory-of-computation/automata-and-languages/pumping-lemma."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

w, path = "1001", [0]
for c in w:
    path.append((2 * path[-1] + int(c)) % 3)
j = next(j for j in range(5) if path[j] in path[:j])
i = path.index(path[j])
x, y, z = w[:i], w[i:j], w[j:]
print(path, x, y, z)
d = Diagram(720, 350)
d.text(20, 20, "(a) States visited on 1001", anchor="start", bold=True)
A, B, C, D = (110, 180), (300, 180), (300, 70), (490, 180)
d.line([(56, 180), (92, 180)], arrow=True)
d.edge(A, B, "1", arrow=True, lw=2.5, color=BLUE)
d.edge(B, C, "0", arrow=True, bend=26, lw=2.5, color=RED)
d.edge(C, B, "0", arrow=True, bend=26, lw=2.5, color=RED)
d.edge(B, D, "1", arrow=True, lw=2.5, color=GREEN)
for p, q in zip((A, B, C, D), (path[0], path[1], path[2], path[4])):
    d.node(*p, q, double=q == 0)
d.text(205, 204, f"x = {x}", color=BLUE, bold=True)
d.text(352, 100, f"y = {y}, the loop", color=RED, bold=True, anchor="start")
d.text(395, 204, f"z = {z}", color=GREEN, bold=True)
d.text(520, 172, "state 0 again,", size=13, anchor="start")
d.text(520, 190, "accepting", size=13, anchor="start")
d.text(20, 236, "(b) Going round the loop i times", anchor="start", bold=True)
for k in range(4):
    s = x + y * k + z
    v = int(s, 2)
    assert v % 3 == 0
    X, Y = (20, 256) if k < 2 else (330, 256)
    Y += 50 * (k % 2)
    d.text(X, Y + 16, f"i = {k}", anchor="start", size=13)
    fills = {n: PALE["blue"] if n < len(x) else PALE["red"] if n < len(s) - len(z) else PALE["green"] for n in range(len(s))}
    d.cells(X + 44, Y, s, w=26, fills=fills)
    d.text(X + 52 + 26 * len(s), Y + 16, f"= {v} = 3 · {v // 3}", anchor="start", size=13)
d.save(__file__)
