"""Composition effect in RNA-seq, and the chance of missing a gene in a single cell.

Left: toy genome of four genes (page example): reads 400, 400, 1200, 50 and 800, 800, 2400, 2000, lengths
2, 1, 4, 0.5 kb; ratio sample 2 / sample 1 from TPM and after median-of-ratios scaling.
Right: (1 - p)^m, the probability that none of m molecules is captured with efficiency p.
Used by genetics/genetic-methods/gene-expression-profiling.
"""
import sys
from math import log2
from pathlib import Path
from statistics import median
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

L, K1, K2 = (2, 1, 4, 0.5), (400, 400, 1200, 50), (800, 800, 2400, 2000)
def tpm(k):
    r = [a / b for a, b in zip(k, L)]
    return [1e6 * v / sum(r) for v in r]
T = [b / a for a, b in zip(tpm(K1), tpm(K2))]
s = median(b / a for a, b in zip(K1, K2))
M = [b / a / s for a, b in zip(K1, K2)]
f = Svg(660, 320, font=13)
f.text(165, 24, "(a) Ratio of sample 2 to sample 1", 14, weight="bold")
Y = lambda r: 190 - 26 * log2(r)
for r, t in ((0.25, "1/4"), (0.5, "1/2"), (1, "1"), (2, "2"), (4, "4"), (8, "8"), (16, "16")):
    f.line(46, Y(r), 51, Y(r))
    f.text(42, Y(r) + 5, t, anchor="end")
f.line(51, Y(0.25), 51, Y(24))
f.line(51, Y(1), 315, Y(1))
for i, g in enumerate("ABCD"):
    x = 70 + 62 * i
    f.rect(x, min(Y(1), Y(T[i])), 22, abs(Y(T[i]) - Y(1)), fill="#e3c1b9", stroke=RED)
    if abs(M[i] - 1) < 1e-9:
        f.line(x + 24, Y(1), x + 46, Y(1), BLUE, 5)
    else:
        f.rect(x + 24, Y(M[i]), 22, Y(1) - Y(M[i]), fill=BLUE, stroke=BLUE)
    f.text(x + 23, 262, "gene " + g)
f.rect(64, 280, 14, 14, fill="#e3c1b9", stroke=RED)
f.text(84, 292, "from TPM", anchor="start")
f.rect(164, 280, 14, 14, fill=BLUE, stroke=BLUE)
f.text(184, 292, "median of ratios", anchor="start")

f.text(505, 24, "(b) Chance of missing a gene", 14, weight="bold")
X = lambda m: 380 + 6.2 * m
Z = lambda p: 242 - 180 * p
f.line(380, 242, 640, 242)
f.line(380, 242, 380, 56)
for p in (0, 0.5, 1):
    f.line(375, Z(p), 380, Z(p))
    f.text(371, Z(p) + 5, f"{p:g}", anchor="end")
for m in (0, 10, 20, 30, 40):
    f.line(X(m), 242, X(m), 247)
    f.text(X(m), 262, str(m))
f.text(510, 284, "mRNA molecules in the cell")
for p, c, d in ((0.05, RED, None), (0.1, BLUE, "7 4"), (0.3, GREEN, "2 4")):
    f.path([(X(m / 2), Z((1 - p) ** (m / 2))) for m in range(81)], c, 2.2, d)
f.text(X(20), Z(0.52), "5% captured", color=RED, anchor="start")
f.text(X(14.5), Z(0.27), "10%", color=BLUE, anchor="start")
f.text(X(4.2), Z(0.27), "30%", color=GREEN, anchor="start")
if __name__ == "__main__":
    f.save(__file__)
    print(tpm(K1), tpm(K2), T, s, M, .9**10, .95**10, .7**10, .9**2,.9**30)
