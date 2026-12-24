"""Space-time diagram of a grow-only counter on three replicas, states computed by element-wise maximum.
Used by computer-networks/distributed-systems/conflict-free-replicated-data-types."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

Y = {"A": 80, "B": 190, "C": 300}
state = {k: (0, 0, 0) for k in Y}
d = Diagram(800, 380)
for k, y in Y.items():
    d.text(30, y, k, size=17, bold=True)
    d.line([(50, y), (780, y)], color=GREY, lw=1)


def show(k, x, what, fill):
    d.box(x - 40, Y[k] - 16, 80, 32, "(" + ",".join(map(str, state[k])) + ")", fill=fill)
    d.text(x, Y[k] + (-29 if k != "C" else 30), what, size=13)
    return state[k]


def count(k, n, x):
    i = "ABC".index(k)
    state[k] = tuple(v + n * (j == i) for j, v in enumerate(state[k]))
    return show(k, x, f"counts {n}", PALE["blue"])


def merge(k, msg, x, what="merge"):
    state[k] = tuple(map(max, state[k], msg))
    return show(k, x, what, PALE["green"])


a = count("A", 2, 120)
count("B", 1, 120)
count("C", 3, 120)
merge("B", a, 270)
b = count("B", 1, 420)
merge("C", b, 540)
merge("C", a, 710, "merge again: no change")
d.line([(160, 90), (232, 172)], color=BLUE, arrow=True)
d.line([(445, 206), (512, 282)], color=BLUE, arrow=True)
d.line([(160, 80), (560, 80), (690, 282)], color=RED, arrow=True, dash="6 4")
d.text(420, 60, "delayed copy of (2,0,0)", size=13, color=RED)
d.text(400, 358, f"value at C: {' + '.join(map(str, state['C']))} = {sum(state['C'])}", size=15, bold=True)
d.save(__file__)
