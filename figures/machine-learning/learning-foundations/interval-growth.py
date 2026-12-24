"""Label patterns realised by intervals on n points against all 2^n patterns, counted by enumeration.
Used by machine-learning/learning-foundations/statistical-learning-theory."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
import math


def patterns(n):
    return len({tuple(a <= i < b for i in range(n)) for a in range(n + 1) for b in range(a, n + 1)})


d = Diagram(640, 330)
N = 12
at = d.axes(80, 270, 470, 220, [(n / N, str(n)) for n in range(0, N + 1, 2)],
            [(k / N, f"{2 ** k}") for k in range(0, N + 1, 2)], "number of points n", "label patterns (log scale)")
full = [at(n / N, n / N) for n in range(1, N + 1)]
part = [at(n / N, math.log2(patterns(n)) / N) for n in range(1, N + 1)]
d.line(full, color=RED, dash="6 4")
d.line(part, color=BLUE, lw=2)
for (a, b), (c, e) in zip(full, part):
    d.node(a, b, r=4, stroke=RED)
    d.node(c, e, r=4, fill=BLUE, stroke=BLUE)
d.text(at(.62, 0)[0], at(0, .78)[1], "all patterns: 2ⁿ", color=RED, anchor="end")
d.text(at(.73, 0)[0], at(0, .4)[1], "intervals: n(n+1)/2 + 1", color=BLUE, anchor="start")
d.line([at(2 / N, 0), at(2 / N, .55)], color=GREY, dash="3 3")
d.text(at(2 / N, 0)[0], at(0, .6)[1], "VC dimension 2", size=13)
d.save(__file__)
