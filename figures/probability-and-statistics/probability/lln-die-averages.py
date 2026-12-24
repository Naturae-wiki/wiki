"""Running averages of three simulated sequences of 10,000 die rolls with a band of two standard deviations.
Used by probability-and-statistics/probability/law-of-large-numbers."""
import math, random, sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, GREY

d = Diagram(660, 380)
N = 10000
f = d.axes(60, 325, 570, 280, [(k / 4, f"{10 ** k:,}") for k in range(5)], [((y - 1) / 5, y) for y in range(1, 7)],
           "number of rolls n (logarithmic scale)", "average of the first n rolls")
P = lambda n, y: f(math.log10(n) / 4, (y - 1) / 5)
ns = sorted({round(10 ** (i / 60)) for i in range(241)})
d.line([P(1, 3.5), P(N, 3.5)], color=INK, lw=1)
s = math.sqrt(35 / 12)
for sg in (1, -1):
    d.line([P(n, 3.5 + sg * 2 * s / math.sqrt(n)) for n in ns if 2 * s / math.sqrt(n) <= 2.5], color=GREY, dash="6 4")
random.seed(7)
for c, w in ((RED, 2.4), (BLUE, 1.6), (GREEN, 1)):
    tot, avg = 0, {}
    for n in range(1, N + 1):
        tot += random.randint(1, 6); avg[n] = tot / n
    d.line([P(n, avg[n]) for n in ns], color=c, lw=w)
x, y = P(30, 4.35); d.text(x + 6, y - 6, "3.5 + 2σ/√n", color=GREY, anchor="start", size=13)
x, y = P(30, 2.65); d.text(x + 6, y + 6, "3.5 − 2σ/√n", color=GREY, anchor="start", size=13)
x, y = P(N, 3.5); d.text(x, y - 24, "μ = 3.5", anchor="end")
d.save(__file__)
