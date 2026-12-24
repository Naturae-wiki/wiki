"""How the F2 distribution of an additive trait changes with the number of loci and with the environment.

Three panels, same parental means (10 and 22 cm): exact F2 genotypic classes for 1 and 3 loci (binomial),
then the 3-locus case with environmental scatter of standard deviation 1.5 cm (solid) and the normal
curve of the same mean and variance (dashed).
Used by content/genetics/quantitative-genetics/polygenic-traits.md
"""
import sys
from math import comb, exp, pi, sqrt
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, RED, BLUE, OCHRE

LOW, HIGH, SD_E = 10, 22, 1.5


def classes(loci):
    step = (HIGH - LOW) / (2 * loci)
    return [(LOW + step * k, comb(2 * loci, k) / 4 ** loci) for k in range(2 * loci + 1)]


def normal(x, mean, sd):
    return exp(-((x - mean) / sd) ** 2 / 2) / (sd * sqrt(2 * pi))


THREE = classes(3)
MEAN = sum(g * p for g, p in THREE)
VG = sum((g - MEAN) ** 2 * p for g, p in THREE)
VP = VG + SD_E ** 2
print("mean", MEAN, "V_G", VG, "V_P", VP)

fig = Svg(660, 332, font=13)
BASE, TOP = 255, 80
for panel, title in enumerate(("1 locus", "3 loci", "3 loci + environment")):
    x0 = 20 + 215 * panel
    X = lambda v: x0 + 190 * (v - 6) / 20
    fig.text(x0 + 95, 28, title, 15, weight="bold")
    fig.line(x0, BASE, x0 + 190, BASE)
    for v in (10, 14, 18, 22):
        fig.line(X(v), BASE, X(v), BASE + 5)
        fig.text(X(v), BASE + 20, str(v))
    fig.text(x0 + 95, BASE + 42, "Height (cm)")
    if panel < 2:
        data = classes(1 if panel == 0 else 3)
        n = 4 if panel == 0 else 64
        top = max(p for _, p in data)
        fig.text(x0 + 95, 50, f"{len(data)} classes, counts out of {n}")
        for g, p in data:
            h = (BASE - TOP - 10) * p / top
            fig.rect(X(g) - 7, BASE - h, 14, h, fill="#c9d6df", stroke=BLUE)
            fig.text(X(g), BASE - h - 6, str(round(p * n)))
    else:
        fig.text(x0 + 95, 50, "continuous distribution")
        mix = lambda v: sum(p * normal(v, g, SD_E) for g, p in THREE)
        scale = (BASE - TOP - 10) / mix(MEAN)
        xs = [6 + 20 * i / 70 for i in range(71)]
        pts = [(X(v), BASE - scale * mix(v)) for v in xs]
        fig.path([(X(6), BASE)] + pts + [(X(26), BASE)], "none", 0, fill="#e3eaee", close=True)
        fig.path(pts, BLUE, 2.4)
        fig.path([(X(v), BASE - scale * normal(v, MEAN, sqrt(VP))) for v in xs], RED, 1.8, "5 5")
fig.line(450, 312, 474, 312, BLUE, 2.4)
fig.text(480, 316, "trait", anchor="start", color=BLUE)
fig.line(530, 312, 554, 312, RED, 1.8, "5 5")
fig.text(560, 316, "normal", anchor="start", color=RED)
fig.save(__file__)
