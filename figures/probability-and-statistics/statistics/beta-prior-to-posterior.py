"""Beta(2,2) prior and the posteriors after 7/10 and 70/100 heads.
Used by probability-and-statistics/statistics/bayesian-inference."""
import sys
from math import lgamma, exp, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY


def pdf(t, a, b):
    return exp(lgamma(a + b) - lgamma(a) - lgamma(b) + (a - 1) * log(t) + (b - 1) * log(1 - t))


d = Diagram(660, 380)
top = 9
at = d.axes(60, 320, 560, 270, [(i / 10, f"{i / 10:.1f}") for i in range(0, 11, 1)],
            [(v / top, v) for v in range(0, 10, 3)], "probability of heads", "density")
for a, b, col, dash in ((2, 2, INK, "3 4"), (9, 5, BLUE, "9 4"), (72, 32, RED, None)):
    d.line([at(i / 400, pdf(i / 400, a, b) / top) for i in range(1, 400)], color=col, lw=2.2, dash=dash)
d.text(*at(.17, .225), "prior Beta(2, 2)", color=INK)
d.text(*at(.42, .345), "after 7 of 10: Beta(9, 5)", color=BLUE)
d.text(*at(.44, .8), "after 70 of 100: Beta(72, 32)", color=RED)
d.save(__file__)
