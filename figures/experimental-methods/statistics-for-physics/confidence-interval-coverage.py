"""Forty simulated experiments and their 95 % confidence intervals for a mean.

Each experiment draws five Gaussian values with true mean 0 and standard deviation 1 (fixed
random seed) and computes mean +/- 2.776 s / sqrt(5), where s is the sample standard deviation
and 2.776 is the 97.5 % point of Student's t distribution with 4 degrees of freedom. Intervals
which miss the true value are drawn dashed, with open markers. The number of misses is whatever
the simulation gives; the expected number is 2 in 40.
Used by content/experimental-methods/statistics-for-physics/confidence-intervals.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/statistics-for-physics/confidence-interval-coverage.py
"""
import random
from math import sqrt
from pathlib import Path
from statistics import mean, stdev

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 340
N_EXP, N, T975 = 40, 5, 2.776
X0, X1, TOP, BOT = 60, 660, 50, 285
Y_MAX = 3.5
rng = random.Random(1937)


def px(i):
    return X0 + (i + 0.5) / N_EXP * (X1 - X0)


def py(v):
    return (TOP + BOT) / 2 - v / Y_MAX * (BOT - TOP) / 2


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<path d="M{X0} {TOP}V{BOT}H{X1}" fill="none" stroke="{INK}"/>',
       f'<path d="M{X0} {py(0):.1f}H{X1}" stroke="{INK}" stroke-width="1.5"/>']
misses = 0
for i in range(N_EXP):
    data = [rng.gauss(0, 1) for _ in range(N)]
    m, half = mean(data), T975 * stdev(data) / sqrt(N)
    miss = abs(m) > half
    misses += miss
    color, dash = (RED, ' stroke-dasharray="5 3"') if miss else (BLUE, "")
    fill = "#ffffff" if miss else color
    out.append(f'<path d="M{px(i):.1f} {py(m - half):.1f}V{py(m + half):.1f}" stroke="{color}" '
               f'stroke-width="2.2"{dash}/><circle cx="{px(i):.1f}" cy="{py(m):.1f}" r="3.8" '
               f'fill="{fill}" stroke="{color}" stroke-width="1.5"/>')
for v in range(-3, 4):
    out.append(f'<path d="M{X0} {py(v):.1f}h-4" stroke="{INK}"/><text x="{X0 - 8}" '
               f'y="{py(v) + 5:.1f}" text-anchor="end">{str(v).replace("-", "−")}</text>')
for i in range(9, N_EXP, 10):
    out.append(f'<path d="M{px(i):.1f} {BOT}v4" stroke="{INK}"/><text x="{px(i):.1f}" '
               f'y="{BOT + 19}" text-anchor="middle">{i + 1}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{BOT + 42}" text-anchor="middle">experiment number</text>')
out.append(f'<text transform="translate(20 {(TOP + BOT) / 2}) rotate(-90)" text-anchor="middle">'
           'estimate − true value (in σ)</text>')
out.append(f'<path d="M70 21h26" stroke="{BLUE}" stroke-width="2.2"/><circle cx="83" cy="21" '
           f'r="3.8" fill="{BLUE}"/><text x="104" y="26">covers the true value: '
           f'{N_EXP - misses} of {N_EXP}</text>')
out.append(f'<path d="M380 21h26" stroke="{RED}" stroke-width="2.2" stroke-dasharray="5 3"/>'
           f'<circle cx="393" cy="21" r="3.8" fill="#ffffff" stroke="{RED}" stroke-width="1.5"/>'
           f'<text x="414" y="26">misses it: {misses} of {N_EXP}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
