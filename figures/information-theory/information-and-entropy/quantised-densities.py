"""Three densities with standard deviation 1, and the entropy of their values rounded to cells of width 2^-k.
Used by information-theory/information-and-entropy/differential-entropy."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, PALE

s = 1 / math.sqrt(2)
R3 = math.sqrt(3)


def cdf_laplace(x):
    return 0.5 * math.exp(x / s) if x < 0 else 1 - 0.5 * math.exp(-x / s)


D = {"Laplace": (lambda x: math.exp(-abs(x) / s) / (2 * s), cdf_laplace, OCHRE, "2 5"),
     "Gaussian": (lambda x: math.exp(-x * x / 2) / math.sqrt(2 * math.pi),
                  lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2))), BLUE, None),
     "uniform": (lambda x: 1 / (2 * R3) if abs(x) < R3 else 0,
                 lambda x: min(1, max(0, (x + R3) / (2 * R3))), RED, "8 5")}


def H(cdf, w):
    n = int(12 / w)
    ps = [cdf((i + 1) * w) - cdf(i * w) for i in range(-n, n)]
    return -sum(p * math.log2(p) for p in ps if p > 1e-15)


d = Diagram(720, 350)
f = d.axes(50, 290, 290, 220, [((x + 4) / 8, x) for x in (-4, -2, 0, 2, 4)], [(v / .8, v) for v in (.2, .4, .6, .8)], "x")
g = d.axes(430, 290, 260, 220, [(k / 5, k) for k in range(6)], [(v / 8, v) for v in (2, 4, 6, 8)], "k, for cells of width 1/2^k")
d.text(195, 20, "densities p(x), all with variance 1", bold=True)
d.text(560, 20, "entropy of the rounded value, bits", bold=True)
for j, (name, (p, c, col, dash)) in enumerate(D.items()):
    xs = [-4 + i / 50 for i in range(401)]
    d.line([f((x + 4) / 8, p(x) / .8) for x in xs], color=col, lw=2, dash=dash)
    d.line([(222, 50 + 20 * j), (250, 50 + 20 * j)], color=col, lw=2, dash=dash)
    d.text(256, 50 + 20 * j, name, color=col, anchor="start")
    d.line([g(k / 5, H(c, 2.0 ** -k) / 8) for k in range(6)], color=col, lw=2, dash=dash)
    print(name, [round(H(c, 2.0 ** -k), 4) for k in range(7)])
h = 0.5 * math.log2(2 * math.pi * math.e)
for k in range(6):
    d.node(*g(k / 5, (h + k) / 8), r=4, stroke=INK)
d.node(450, 50, r=4)
d.text(460, 50, "2.047 + k (Gaussian)", anchor="start", size=13)
d.save(__file__)
