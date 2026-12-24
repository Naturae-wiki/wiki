"""Vegetative segregation computed exactly: a cell with N organelle genomes copies them all and gives
N of the 2N, drawn at random, to each daughter (hypergeometric sampling), division after division.

Left: distribution of the mutant share along cell lines that start at 10 of 20 copies.
Right: fraction of cell lines that have become pure, for N = 10, 20 and 50.
Used by content/genetics/classical-genetics/extranuclear-inheritance.md
"""
import sys
from math import comb
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN


def divide(d, n):
    out = [0.0] * (n + 1)
    for k, p in enumerate(d):
        for j in range(max(0, 2 * k - n), min(n, 2 * k) + 1):
            out[j] += p * comb(2 * k, j) * comb(2 * n - 2 * k, n - j) / comb(2 * n, n)
    return out


def history(n, gens):
    d = [0.0] * (n + 1)
    d[n // 2] = 1.0
    rows = [d]
    for _ in range(gens):
        rows.append(divide(rows[-1], n))
    return rows


fig = Svg(660, 372, font=13)
fig.text(160, 20, "Share of mutant copies, N = 20", 14, weight="bold")
rows = history(20, 80)
x0, bw = 44, 11
for i, g in enumerate((5, 20, 80)):
    base = 116 + 97 * i
    fig.line(x0 - 4, base, x0 + 21 * bw + 4, base, INK, 1.2)
    for k, p in enumerate(rows[g]):
        h = 150 * p
        if h > 0.6:
            fig.rect(x0 + k * bw + 1, base - h, bw - 2, h, fill=RED if k in (0, 20) else "#d9c9a8", stroke=INK, width=0.8)
    fig.text(x0 + 10.5 * bw, base - 62, f"after {g} divisions")
for k, s in ((0, "0"), (10, "0.5"), (20, "1")):
    fig.text(x0 + (k + 0.5) * bw, 328, s)
fig.text(x0 + 10.5 * bw, 350, "mutant share (dark: pure lines)")

ax, ay, w, h = 376, 310, 260, 262
fig.text(ax + w / 2, 20, "Fraction of pure cell lines", 14, weight="bold")
fig.line(ax, ay, ax + w, ay, INK, 1.2)
fig.line(ax, ay, ax, ay - h, INK, 1.2)
for g in range(0, 101, 20):
    x = ax + g / 100 * w
    fig.line(x, ay, x, ay + 4, INK, 1.2)
    fig.text(x, 328, str(g))
for v in (0, 0.5, 1):
    y = ay - v * h
    fig.line(ax - 4, y, ax, y, INK, 1.2)
    fig.text(ax - 9, y + 4, f"{v:g}", anchor="end")
fig.line(ax, ay - h / 2, ax + w, ay - h / 2, INK, 0.8, "3 4")
fig.text(ax + w / 2, 350, "cell divisions")
for n, c, dash, lx, ly in ((10, RED, None, 32, 0.9), (20, BLUE, "7 4", 62, 0.57), (50, GREEN, "2 4", 78, 0.22)):
    pts = [(ax + g / 100 * w, ay - (r[0] + r[n]) * h) for g, r in enumerate(history(n, 100)) if g % 2 == 0]
    fig.path(pts, c, 2.2, dash)
    fig.text(ax + lx / 100 * w, ay - ly * h, f"N = {n}", 14, c, anchor="end" if n < 20 else "start")
fig.save(__file__)
