"""Progress graph of two threads that each add 1 to a shared counter with load, add, store. Every interleaving is a path
to the right and upwards; the states in which both have loaded and not stored are found by enumeration.
Page operating-systems/concurrency/race-conditions-and-mutual-exclusion."""
import sys
from itertools import combinations
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, RED, BLUE, GREY


def run(order, x=5):
    reg, pc, states = {}, {"A": 0, "B": 0}, [(0, 0)]
    for t in order:
        if pc[t] == 0:
            reg[t] = x
        elif pc[t] == 1:
            reg[t] += 1
        else:
            x = reg[t]
        pc[t] += 1
        states.append((pc["A"], pc["B"]))
    return x, states


runs = [run("".join("A" if k in c else "B" for k in range(6))) for c in combinations(range(6), 3)]
good = set().union(*(s for x, s in runs if x == 7))
bad = {p for x, s in runs if x == 6 for p in s} - good
inner = {(a, b) for a in (1, 2) for b in (1, 2)}
assert all((x == 6) == bool(inner & set(s)) for x, s in runs) and len(runs) == 20
print(sum(x == 7 for x, s in runs), "of", len(runs), "correct")

d = Diagram(700, 370)
X0, Y0, U, V = 110, 300, 100, 80
P = lambda a, b: (X0 + a * U, Y0 - b * V)
d.box(X0 + 0.72 * U, Y0 - 2.28 * V, 1.56 * U, 1.56 * V, fill=PALE["red"], stroke=RED, dash="5 4")
d.text(X0 + 1.5 * U, Y0 - 1.5 * V - 9, "both have loaded,", size=13, color=RED)
d.text(X0 + 1.5 * U, Y0 - 1.5 * V + 9, "neither has stored", size=13, color=RED)
for i in range(4):
    d.line([P(i, 0), P(i, 3)], color="#cfc9c0", lw=1)
    d.line([P(0, i), P(3, i)], color="#cfc9c0", lw=1)
for i, s in enumerate(("load", "add", "store")):
    d.text(X0 + (i + .5) * U, Y0 + 20, s, size=13)
    d.text(X0 - 14, Y0 - (i + .5) * V, s, size=13, anchor="end")
d.text(X0 + 1.5 * U, Y0 + 44, "progress of thread A", size=14, bold=True)
d.text(X0 - 60, Y0 - 3 * V - 24, "progress of thread B", size=14, bold=True, anchor="start")
paths = {}
for order, col, dash, off in (("AAABBB", BLUE, None, 0), ("ABAABB", RED, "7 4", 0)):
    x, st = run(order)
    paths[order] = x
    pts = [P(*p) for p in st]
    # drawn as shapes so that they stay above the shaded region
    n = len(d.lines)
    if col == RED:
        pts = [(a + (0 if q[0] < 3 else -7), b - (0 if q[1] else 7) * 1) for (a, b), q in zip(pts, st)]
    d.line(pts, color=col, lw=3, dash=dash, arrow=True)
    d.shapes.append(d.lines.pop(n))
for a in range(4):
    for b in range(4):
        d.node(*P(a, b), r=5, fill=RED if (a, b) in inner else "#ffffff")
for y, col, dash, l1, l2 in ((110, BLUE, None, "A, A, A, B, B, B", f"5 becomes {paths['AAABBB']}"),
                             (180, RED, "7 4", "A, B, A, A, B, B", f"5 becomes {paths['ABAABB']}")):
    d.line([(450, y), (492, y)], color=col, lw=3, dash=dash)
    d.text(504, y - 9, l1, size=14, anchor="start")
    d.text(504, y + 11, l2, size=14, anchor="start", color=col)
d.save(__file__)
