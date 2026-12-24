"""Information about a fair bit left after k noisy copies, each flipping it with probability 0.1.
Used by information-theory/information-and-entropy/data-processing-inequality."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, BLUE, INK


def info(e):
    return 1.0 if e == 0 else 1 + e * math.log2(e) + (1 - e) * math.log2(1 - e)


d = Diagram(680, 340)
x0, y0, h, step = 60, 260, 200, 74
f = d.axes(x0, y0, 600, h + 10, [], [(v / 1.2, v) for v in (.25, .5, .75, 1)], "", "bits about the source")
for k in range(8):
    e = (1 - .8 ** k) / 2
    v = info(e)
    x = x0 + 18 + k * step
    d.box(x, y0 - v / 1.2 * (h + 10), 46, v / 1.2 * (h + 10), fill=PALE["blue"], stroke=BLUE)
    d.text(x + 23, y0 - v / 1.2 * (h + 10) - 11, f"{v:.3f}")
    d.text(x + 23, y0 + 16, "X" if k == 0 else f"copy {k}")
    d.text(x + 23, y0 + 38, f"{e:.3f}")
d.text(x0 + 300, y0 + 60, "probability that the copy differs from X (bottom row)", size=13)
d.save(__file__)
