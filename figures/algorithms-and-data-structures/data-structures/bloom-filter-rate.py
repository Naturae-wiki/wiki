"""False positive rate (1 - exp(-k n/m))^k against k for 6, 10 and 14 bits per key, with the best integer k.
Used by algorithms-and-data-structures/data-structures/bloom-filters."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

from math import exp, log10


def rate(c, k):
    return (1 - exp(-k / c)) ** k


d = Diagram(700, 360)
LO, KMAX = -4, 15
at = d.axes(80, 300, 500, 250, [(k / KMAX, k) for k in range(1, KMAX + 1)],
            [((e - LO) / -LO, s) for e, s in ((0, "1"), (-1, "0.1"), (-2, "0.01"), (-3, "0.001"), (-4, "0.0001"))],
            "number of hash functions k", "false positive rate (logarithmic scale)")
for c, col, dash in ((6, RED, "2 3"), (10, BLUE, None), (14, GREEN, "8 4")):
    pt = lambda k: at(k / KMAX, (log10(rate(c, k)) - LO) / -LO)
    ks = [1 + i / 10 for i in range(10 * (KMAX - 1) + 1)]
    d.line([pt(k) for k in ks], color=col, dash=dash, lw=2)
    best = min(range(1, KMAX + 1), key=lambda k: rate(c, k))
    d.node(*pt(best), r=5, fill=col, stroke=col)
    x, y = pt(best)
    d.text(x, y + 20, f"k = {best}: {rate(c, best):.2g}", size=13, color=col)
    d.text(590, pt(KMAX)[1], f"{c} bits per key", size=13, color=col, anchor="start")
d.save(__file__)
