"""Joint probability tables with margins: overlapping coin tosses, and X with its square.
Used by probability-and-statistics/probability/joint-distributions-and-covariance."""
import itertools
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

tosses = [(a + b, b + c) for a, b, c in itertools.product((0, 1), repeat=3)]
squares = [(x, x * x) for x in (-1, 0, 1)]
d = Diagram(680, 330)
C = 56
for x0, title, pairs in ((50, "Overlapping tosses", tosses), (400, "Y is the square of X", squares)):
    n = len(pairs)
    xs, ys = sorted({p[0] for p in pairs}), sorted({p[1] for p in pairs}, reverse=True)
    d.text(x0 + 1.5 * C, 16, title, bold=True)
    y0 = 44
    for j, y in enumerate(ys):
        d.text(x0 - 12, y0 + (j + .5) * C, y, anchor="end")
        for i, x in enumerate(xs):
            k = pairs.count((x, y))
            d.box(x0 + i * C, y0 + j * C, C, C, f"{k}/{n}" if k else "0",
                  fill=[("#ffffff"), PALE["blue"], "#b3c8d8"][k])
        k = sum(p[1] == y for p in pairs)
        d.box(x0 + 3 * C + 8, y0 + j * C, C, C, f"{k}/{n}", fill=PALE["grey"], dash="4 3")
    yb = y0 + len(ys) * C
    for i, x in enumerate(xs):
        d.box(x0 + i * C, yb + 8, C, C, f"{sum(p[0] == x for p in pairs)}/{n}", fill=PALE["grey"], dash="4 3")
        d.text(x0 + (i + .5) * C, yb + C + 22, str(x).replace("-", "−"))
    d.text(x0 - 16, y0 - 14, "y", italic=True)
    d.text(x0 + 3 * C + 14, yb + C + 22, "x", italic=True)
    d.text(x0 + 3.5 * C + 8, y0 - 12, "total", size=13)
    E = lambda g: Fr(sum(g(*p) for p in pairs), n)
    mx, my = E(lambda x, y: x), E(lambda x, y: y)
    cov = E(lambda x, y: x * y) - mx * my
    vx, vy = E(lambda x, y: x * x) - mx ** 2, E(lambda x, y: y * y) - my ** 2
    d.text(x0 + 1.5 * C, yb + C + 48, f"covariance {cov}, correlation {float(cov) / math.sqrt(vx * vy):g}", size=13)
d.save(__file__)
