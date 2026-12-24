"""Six symmetric random walks of 400 steps with the curves of one and two standard deviations.
Used by probability-and-statistics/stochastic-processes/random-walks."""
import random
import sys
from math import sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY

rng = random.Random(4)
n, m = 400, 50
d = Diagram(680, 400)
at = d.axes(60, 345, 540, 300, [(i / 4, 100 * i) for i in range(5)],
            [((v + m) / (2 * m), v) for v in range(-40, 41, 20)], "number of steps n", "position")
P = lambda t, s: at(t / n, (s + m) / (2 * m))
d.line([P(0, 0), P(n, 0)], color=GREY, lw=1)
for col in (BLUE, RED, GREEN, OCHRE, INK, GREY):
    s, pts = 0, [P(0, 0)]
    for t in range(1, n + 1):
        s += rng.choice((-1, 1))
        if t % 2 == 0:
            pts.append(P(t, s))
    d.line(pts, color=col, lw=1.1)
for c, dash in ((1, "8 4"), (2, "2 4")):
    for sg in (1, -1):
        d.line([P(t, sg * c * sqrt(t)) for t in range(0, n + 1, 4)], lw=2, dash=dash)
        name = ("+" if sg > 0 else "−") + ("" if c == 1 else "2") + "√n"
        d.text(P(n, 0)[0] + 10, P(n, sg * c * sqrt(n))[1], name, anchor="start")
d.save(__file__)
