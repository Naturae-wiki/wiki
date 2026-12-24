"""Costs of ski rental strategies against the number of days, B = 10 (page: online-algorithms)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

B, N, M = 10, 20, 24
cost = lambda t, D: D if D < t else t - 1 + B  # buy on day t
d = Diagram(720, 400)
f = d.axes(60, 345, 480, 310, [(x / N, x) for x in range(0, N + 1, 5)], [(y / M, y) for y in range(0, M + 1, 5)],
           "days of skiing, D", "cost", size=13)
days = range(1, N + 1)
for g, c, dash, r in ((lambda D: D, GREY, "2 4", 0), (lambda D: cost(1, D), OCHRE, "8 4", 0),
                      (lambda D: cost(B, D), RED, None, 4), (lambda D: min(D, B), BLUE, None, 0)):
    pts = [f(D / N, g(D) / M) for D in days]
    if g(1) == B:
        pts = [(x, y - 3) for x, y in pts]
    d.line(pts, color=c, lw=2.5 if not r else 1.5, dash=dash)
    for x, y in pts:
        if r:
            d.node(x, y, r=r, fill=c, stroke=c)
lab = lambda g, s, c, dy=0: d.text(552, f(1, g / M)[1] + dy, s, size=13, color=c, anchor="start")
lab(20, "always rent", INK, -8)
lab(19, "break-even: 19", RED, 8)
lab(10, "buy on day 1: 10", INK, -12)
lab(10, "optimum: min(D, 10)", BLUE, 8)
d.save(__file__)
