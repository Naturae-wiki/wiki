"""DPLL on the six-clause example: the two branches for a, with the literal forced at each step and
the clause that forces it, computed by running unit propagation.
Used by theory-of-computation/computational-complexity/satisfiability-problem."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, GREY, PALE

CLAUSES = [(1, 2), (1, -2, 3), (1, -3, 4), (-2, -4), (-1, 3, 4), (-1, -3)]


def lit(l):
    return ("¬" if l < 0 else "") + "abcd"[abs(l) - 1]


def name(c):
    return " or ".join(lit(l) for l in c)


def propagate(first):
    true, steps = [first], []
    while True:
        for c in CLAUSES:
            if any(l in true for l in c):
                continue
            left = [l for l in c if -l not in true]
            if not left:
                return steps, c
            if len(left) == 1:
                true.append(left[0])
                steps.append((left[0], c))
                break
        else:
            return steps, None


d = Diagram(720, 420)
d.box(300, 14, 120, 34, "choose a", fill=PALE["grey"], r=6)
for first, x in ((-1, 170), (1, 550)):
    steps, bad = propagate(first)
    val = lambda l: f"{'abcd'[abs(l) - 1]} = {'true' if l > 0 else 'false'}"
    d.line([(330 if first < 0 else 390, 48), (x, 90)], arrow=True)
    d.box(x - 55, 90, 110, 34, val(first), fill=PALE["ochre"], r=6)
    y = 124
    for l, c in steps:
        d.line([(x, y), (x, y + 40)], arrow=True)
        d.text(x + 12, y + 19, name(c), size=13, anchor="start")
        d.box(x - 55, y + 40, 110, 34, val(l), fill=PALE["blue"], r=6)
        y += 74
    d.line([(x, y), (x, y + 24)], arrow=True)
    if bad:
        d.box(x - 125, y + 24, 250, 34, f"conflict: {name(bad)} is violated", fill=PALE["red"], r=6, dash="5 3", size=13)
    else:
        d.box(x - 125, y + 24, 250, 34, "all six clauses satisfied", fill=PALE["green"], r=6, lw=2.5, size=13)
d.text(36, 107, "chosen", size=13, color=GREY)
d.text(36, 181, "forced", size=13, color=GREY)
d.text(36, 255, "forced", size=13, color=GREY)
d.text(36, 329, "forced", size=13, color=GREY)
d.save(__file__)
