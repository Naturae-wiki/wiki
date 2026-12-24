"""Left: capacity of the binary symmetric and erasure channels. Right, for flip probability 0.05:
the random coding upper bound on the block error at rates 0.5 and 0.6, and the converse lower bound at rate 0.8.
All computed. Used by information-theory/channel-coding/channel-capacity."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

from math import comb, log2, log10
h = lambda p: 0 if p in (0, 1) else -p * log2(p) - (1 - p) * log2(1 - p)
P = .05
C = 1 - h(P)


def bound(n, R):
    """Smallest over the radius r of P(more than r flips) + 2^(nR) |ball of radius r| / 2^n."""
    best, ball, inside = 1, 0, 0
    for r in range(n + 1):
        ball += comb(n, r)
        inside += comb(n, r) * P**r * (1 - P)**(n - r)
        best = min(best, max(0, 1 - inside) + 2 ** (n * R - n + log2(ball)))
    return best


d = Diagram(780, 330)
f = d.axes(50, 270, 270, 215, [(0, "0"), (.25, "0.25"), (.5, "0.5"), (.75, "0.75"), (1, "1")],
           [(0, "0"), (.5, "0.5"), (1, "1")], "flip or erasure probability", "capacity (bits per use)")
d.line([f(i / 100, 1 - h(i / 100)) for i in range(101)], color=BLUE, lw=2.5)
d.line([f(0, 1), f(1, 0)], color=RED, lw=2, dash="7 4")
d.text(*f(.40, .72), "erasure", color=RED, anchor="start")
d.text(*f(.24, .08), "flip", color=BLUE)
X, Y = lambda n: (n - 50) / 450, lambda e: 1 + log10(e) / 5
g = d.axes(420, 270, 270, 215, [(X(n), str(n)) for n in (50, 200, 350, 500)],
           [(1 - k / 5, s) for k, s in enumerate(("1", "0.1", "0.01", "10⁻³", "10⁻⁴", "10⁻⁵"))],
           "block length n", "bound on the block error probability")
ns = range(50, 501, 25)
for R, c, da in ((.5, BLUE, None), (.6, GREEN, "7 4")):
    pts = [(n, bound(n, R)) for n in ns]
    print(R, pts)
    pts = [(n, e) for n, e in pts if e >= 1e-5]
    d.line([g(X(n), Y(e)) for n, e in pts], color=c, lw=2.5, dash=da)
    x, y = g(X(pts[-1][0]), Y(pts[-1][1]))
    d.text(x + 8, y, f"R = {R}", color=c, anchor="start", size=13)
R = .8
pts = [(n, 1 - C / R - 1 / (n * R)) for n in ns]
print(C, pts[0], pts[-1])
d.line([g(X(n), Y(e)) for n, e in pts], color=RED, lw=2.5, dash="2 3")
d.text(g(1, 0)[0] + 8, g(0, Y(pts[-1][1]))[1], "R = 0.8", color=RED, anchor="start", size=13)
d.save(__file__)
