"""Left: the nested fragments of a chain-termination reaction for a ten-base read, sorted by length.
Right: Poisson probability that a base is covered by k reads, for mean coverage 5 and 30.

Used by content/genetics/genetic-methods/dna-sequencing.md
"""
import sys
from math import exp, lgamma, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 370)
READ = "TCGATAGCCA"
COL = dict(A=GREEN, C=BLUE, G=INK, T=RED)

fig.text(155, 24, "Fragments sorted by length", 15, weight="bold")
S = 17
for n in range(1, len(READ) + 1):                # shortest fragment at the bottom
    y = 306 - 25 * (n - 1)
    fig.rect(24, y - 6, 56, 12, fill="#ddd5c6", width=1)
    if n > 1:
        xs = " ".join(str(92 + S * i) for i in range(n - 1))
        fig.raw(f'<text x="{xs}" y="{y + 5}" font-size="14" fill="{INK}" text-anchor="middle">{READ[:n - 1]}</text>')
    x, b = 92 + S * (n - 1), READ[n - 1]
    fig.rect(x - 8, y - 9, 16, 18, fill=COL[b], stroke=COL[b], width=1)
    fig.text(x, y + 5, b, 14, "#fff", weight="bold")
fig.text(52, 336, "primer", 13)
fig.text(180, 336, "new strand, 5' to 3'", 13)
fig.arrow(292, 312, 292, 76)
fig.text(292, 62, "longer", 13)
fig.text(292, 336, "read up", 13)

X0, Y0, W, H, KMAX, PMAX = 385, 306, 255, 236, 50, 0.20
fig.text(510, 24, "How many reads cover a base", 15, weight="bold")
fig.line(X0, Y0, X0 + W, Y0)
fig.line(X0, Y0, X0, Y0 - H)
for k in range(0, 51, 10):
    x = X0 + W * k / KMAX
    fig.line(x, Y0, x, Y0 + 5)
    fig.text(x, Y0 + 19, str(k), 13)
for p in (0, 0.1, 0.2):
    y = Y0 - H * p / PMAX
    fig.line(X0 - 5, y, X0, y)
    fig.text(X0 - 9, y + 5, f"{p:g}", 13, anchor="end")
fig.text(X0 + W / 2, 348, "reads over the base, k", 13)
fig.text(X0 + 8, 62, "probability", 13, anchor="start")
for lam, color, dash in ((5, RED, "5 4"), (30, BLUE, None)):
    pts = []
    for k in range(KMAX + 1):
        p = exp(k * log(lam) - lam - lgamma(k + 1))
        pts.append((X0 + W * k / KMAX, Y0 - H * p / PMAX))
    fig.path(pts, color, 1.6, dash)
    dots = "".join(f"M{x:.1f},{y:.1f}h0" for x, y in pts)    # round caps make the dots
    fig.raw(f'<path d="{dots}" stroke="{color}" stroke-width="5" stroke-linecap="round"/>')
fig.text(X0 + 52, 120, "mean 5", 14, RED, "start")
fig.text(X0 + W * 0.6, 205, "mean 30", 14, BLUE)
fig.save(__file__)
