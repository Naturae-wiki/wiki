"""Truncation selection for one generation: parents, selected fifth, and offspring distribution.

Normal trait, mean 50 cm, standard deviation 8 cm, heritability 0.4, best 20 per cent kept.
The offspring curve has the variance expected after selection (infinitesimal model).
Used by content/genetics/quantitative-genetics/breeders-equation.md
"""
import sys
from math import sqrt
from pathlib import Path
from statistics import NormalDist

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

MEAN, SD, H2, KEEP = 50, 8, 0.4, 0.2
Z = NormalDist()
t = Z.inv_cdf(1 - KEEP)
i = Z.pdf(t) / KEEP
S, R, CUT = i * SD, H2 * i * SD, MEAN + t * SD
VA = H2 * SD ** 2
va2 = VA * (1 - H2 * i * (i - t)) / 2 + VA / 2
SD2 = sqrt(va2 + (1 - H2) * SD ** 2)

fig = Svg(660, 440)
X = lambda v: 40 + (v - 22) / 60 * 580
XS = [22 + 60 * k / 80 for k in range(81)]


def bell(base, mean, sd, color):
    d = NormalDist(mean, sd)
    H = lambda v: base - 2600 * d.pdf(v)
    fig.path([(X(v), H(v)) for v in XS], color, 2.4)
    fig.line(40, base, 620, base)
    for v in range(30, 81, 10):
        fig.line(X(v), base, X(v), base + 5)
        fig.text(X(v), base + 20, str(v), 13)
    return H


d = NormalDist(MEAN, SD)
tail = [CUT + (82 - CUT) * k / 30 for k in range(31)]
fig.path([(X(CUT), 180)] + [(X(v), 180 - 2600 * d.pdf(v)) for v in tail] + [(X(82), 180)],
         OCHRE, 1, fill="#e6cf9f", close=True)
bell(180, MEAN, SD, BLUE)
bell(385, MEAN + R, SD2, RED)
for y1, y2 in ((35, 180), (208, 385)):  # leave the axis number 50 free
    fig.line(X(MEAN), y1, X(MEAN), y2, INK, 1.4, "5 4")
fig.line(X(MEAN + S), 35, X(MEAN + S), 180, OCHRE, 1.8, "2 4")
fig.line(X(MEAN + R), 238, X(MEAN + R), 385, RED, 1.8, "2 4")
fig.arrow(X(MEAN), 40, X(MEAN + S), 40)
fig.text(X(MEAN + S) + 10, 45, f"S = {S:.1f} cm", 14, anchor="start")
fig.arrow(X(MEAN), 242, X(MEAN + R), 242)
fig.text(X(MEAN + R) + 10, 246, f"R = {R:.1f} cm", 14, anchor="start")
fig.text(40, 70, "Parents' generation", 15, BLUE, "start", "bold")
fig.text(X(66), 110, "selected 20%", 14, INK, "start")
fig.text(40, 275, "Offspring", 15, RED, "start", "bold")
fig.text(330, 428, "height (cm)", 14)
fig.save(__file__)
