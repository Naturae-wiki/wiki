"""Left: exact distribution of the comparisons of randomised quicksort on 8 distinct elements,
from the recursion over the pivot. Right: the check of a wrong matrix product with each of the
four vectors of zeros and ones. Used by
algorithms-and-data-structures/design-techniques/randomised-algorithms."""
import sys
from functools import lru_cache
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, RED, BLUE, PALE


@lru_cache(None)
def dist(n):
    if n < 2:
        return {0: Fraction(1)}
    out = {}
    for k in range(n):
        for a, p in dist(k).items():
            for b, q in dist(n - 1 - k).items():
                out[a + b + n - 1] = out.get(a + b + n - 1, 0) + p * q / n
    return out


D = dist(8)
mean = float(sum(k * v for k, v in D.items()))
print(mean, {k: float(v) for k, v in D.items()})
d = Diagram(780, 330)
d.text(20, 18, "(a) Las Vegas: the answer is right, the cost varies", size=14, anchor="start", bold=True)
at = d.axes(60, 270, 310, 200, [((k - 12.5) / 16, k) for k in range(13, 29, 3)],
            [(p / .25, f"{p:.2f}") for p in (0, .05, .1, .15, .2)],
            "comparisons for 8 distinct elements", "probability")
for k, v in D.items():
    (x, y), (_, y0) = at((k - 12.9) / 16, float(v) / .25), at(0, 0)
    d.box(x, y, 310 / 16 * .8, y0 - y, fill=PALE["blue"], stroke=BLUE, lw=1)
x = at((mean - 12.5) / 16, 0)[0]
d.line([(x, 270), (x, 80)], color=RED, lw=2, dash="5 3")
d.text(x + 6, 82, f"mean {mean:.1f}", color=RED, size=13, anchor="start")

A, B, C = ((1, 2), (3, 4)), ((2, 0), (1, 2)), ((4, 4), (9, 9))
mul = lambda M, v: tuple(sum(a * b for a, b in zip(row, v)) for row in M)
X, Y, H = 420, 66, 42
W = (62, 92, 92, 94)
d.text(X - 10, 18, "(b) Monte Carlo: fixed cost, the answer may be wrong", size=13, anchor="start", bold=True)
xs = [X + sum(W[:i]) for i in range(5)]
for x, w, s in zip(xs, W, ("r", "A(Br)", "Cr", "verdict")):
    d.text(x + w / 2, Y - 14, s, bold=True)
for i, r in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
    u, v = mul(A, mul(B, r)), mul(C, r)
    for x, w, s in zip(xs, W, (r, u, v, "missed" if u == v else "caught")):
        d.box(x, Y + i * H, w, H, s, fill=PALE["red"] if u == v else PALE["green"], stroke=GREY, lw=1,
              bold=s in ("missed", "caught"))
d.text(X, Y + 4 * H + 26, "True product AB: rows (4, 4) and (10, 8).", size=13, anchor="start")
d.text(X, Y + 4 * H + 48, "Claimed product C: rows (4, 4) and (9, 9).", size=13, anchor="start")
d.save(__file__)
