"""Left: Punnett square of the cross Rr x Rr. Right: fraction of F2 with the dominant trait in Mendel's
seven monohybrid experiments (counts from Biology 2e, module m66486), with bars of two standard deviations.

Used by content/genetics/classical-genetics/mendels-law-of-segregation.md
"""
import sys
from math import sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

DATA = [("Flower colour", 705, 224), ("Flower position", 651, 207), ("Plant height", 787, 277),
        ("Seed shape", 5474, 1850), ("Seed colour", 6022, 2001), ("Pod shape", 882, 299), ("Pod colour", 428, 152)]

fig = Svg(660, 330)
fig.text(140, 24, "(a) Cross Rr × Rr", weight="bold")
fig.text(445, 24, "(b) Mendel's seven F_2 counts", weight="bold")

# (a) Punnett square
X0, Y0, S = 76, 88, 86
fig.text(X0 + S, 50, "pollen gametes", 13)
fig.text(28, Y0 + S - 8, "egg", 13)
fig.text(28, Y0 + S + 8, "cells", 13)
for i, g in enumerate("Rr"):
    fig.text(X0 + S * (i + 0.5), 76, f"{g}  (1/2)", 14)
    fig.text(X0 - 14, Y0 + S * (i + 0.5) + 5, g, 14)
    for j, h in enumerate("Rr"):
        geno = "".join(sorted(g + h))
        x, y = X0 + S * j, Y0 + S * i
        fig.rect(x, y, S, S, fill="#efe3c8" if "R" in geno else "#fff")
        fig.text(x + S / 2, y + 34, geno, 18, weight="bold")
        fig.text(x + S / 2, y + 54, "round" if "R" in geno else "wrinkled", 13)
        fig.text(x + S / 2, y + 73, "1/4", 13)
fig.text(X0 + S, 286, "1/4 RR + 1/2 Rr + 1/4 rr", 14)
fig.text(X0 + S, 308, "3 round : 1 wrinkled", 14)

# (b) observed fractions
L, R, LO, HI = 415, 575, 0.70, 0.80
px = lambda f: L + (f - LO) / (HI - LO) * (R - L)
top, step, base = 72, 27, 262
fig.line(px(0.75), 50, px(0.75), base, RED, 1.6, "5 4")
fig.text(px(0.75), 44, "3/4", 13, RED)
fig.text(620, 44, "n", 13, italic=True)
for k, (name, dom, rec) in enumerate(DATA):
    n, y = dom + rec, top + k * step
    f, sd = dom / n, sqrt(0.75 * 0.25 / n)
    fig.text(L - 12, y + 5, name, 13, anchor="end")
    fig.line(px(f - 2 * sd), y, px(f + 2 * sd), y, BLUE, 2)
    for s in (-2, 2):
        fig.line(px(f + s * sd), y - 4, px(f + s * sd), y + 4, BLUE, 2)
    fig.circle(px(f), y, 4, fill=BLUE, stroke=BLUE)
    fig.text(620, y + 5, str(n), 13)
fig.line(L, base, R, base)
for t in (0.70, 0.75, 0.80):
    fig.line(px(t), base, px(t), base + 5)
    fig.text(px(t), base + 20, f"{t:.2f}", 13)
fig.text((L + R) / 2, base + 44, "fraction with the dominant trait", 13)
fig.save(__file__)
