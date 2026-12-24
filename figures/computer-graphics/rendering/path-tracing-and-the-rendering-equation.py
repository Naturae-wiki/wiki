"""Error of uniform and cosine sampling for a sky with radiance cos(theta). Used by path-tracing-and-the-rendering-equation."""
import math
import random
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

random.seed(3)
d = Diagram(620, 380)
NS, TRIALS = [4 ** k for k in range(6)], 400
XMAX, LO, HI = 1024, -3, 0                 # N from 1 to 1024, error from 0.001 to 1
at = d.axes(90, 310, 470, 270, [(math.log(n, XMAX), n) for n in NS],
            [((k - LO) / (HI - LO), 10.0 ** k if k else 1) for k in range(LO, HI + 1)],
            "samples N", "")
d.text(90, 20, "root mean square error", size=13, anchor="start")


def pos(n, e):
    return at(math.log(n, XMAX), (math.log10(e) - LO) / (HI - LO))


for name, f, var, col, dash, dy in (
        ("uniform sampling", lambda u: 2 * u * u, 16 / 45, RED, None, -22),
        ("cosine sampling", lambda u: math.sqrt(u), 1 / 18, BLUE, "6 4", 26)):
    d.line([pos(n, math.sqrt(var / n)) for n in (1, XMAX)], color=col, dash=dash, lw=2)
    for n in NS:
        sq = [(sum(f(random.random()) for _ in range(n)) / n - 2 / 3) ** 2 for _ in range(TRIALS)]
        d.node(*pos(n, math.sqrt(sum(sq) / TRIALS)), r=4, fill=col, stroke=col)
    x, y = pos(24, math.sqrt(var / 24))
    d.text(x + (10 if dy < 0 else -10), y + dy, name, color=col, anchor="start" if dy < 0 else "end")
d.save(__file__)
