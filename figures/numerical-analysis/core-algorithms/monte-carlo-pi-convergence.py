"""Monte Carlo estimate of pi against the number of samples, with the predicted error band.

Points are drawn uniformly in the unit square (numpy generator, seed 2024) and score 4 when they
fall inside the quarter circle, so the running mean estimates pi. The shaded band is
pi +- sigma / sqrt(N) with sigma = 4 sqrt(p (1 - p)) = 1.642, p = pi / 4: about two thirds of
the estimates should fall inside it, and its width shrinks only as N^(-1/2).
Used by content/numerical-analysis/core-algorithms/monte-carlo-methods.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/numerical-analysis/core-algorithms/monte-carlo-pi-convergence.py
"""
from math import log10, pi, sqrt
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
NMAX = 10 ** 6
xy = np.random.default_rng(2024).random((NMAX, 2))
score = 4.0 * (xy[:, 0] ** 2 + xy[:, 1] ** 2 < 1)
running = np.cumsum(score) / np.arange(1, NMAX + 1)
sigma = 4 * sqrt(pi / 4 * (1 - pi / 4))
Ns = [round(10 ** (e / 4)) for e in range(4, 25)]          # 10 ... 10^6, four per decade

W, H = 640, 320
X0, X1, Y0, Y1 = 70, 610, 272, 20
YLO, YHI = 2.6, 3.7


def px(n):
    return round(X0 + (log10(n) - 1) / 5 * (X1 - X0))


def py(v):
    v = min(max(v, YLO), YHI)
    return round(Y0 - (v - YLO) / (YHI - YLO) * (Y0 - Y1))


s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
grid = [10 ** (e / 20) for e in range(20, 121)]
upper = " ".join(f"{px(n)},{py(pi + sigma / sqrt(n))}" for n in grid)
lower = " ".join(f"{px(n)},{py(pi - sigma / sqrt(n))}" for n in reversed(grid))
s.append(f'<polygon points="{upper} {lower}" fill="{BLUE}" fill-opacity="0.18" stroke="{BLUE}" '
         f'stroke-dasharray="4 3"/>')
s.append(f'<path d="M{X0} {py(pi)}H{X1}" stroke="{INK}" stroke-dasharray="7 4"/>')
s.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
for v in (2.8, 3.0, 3.2, 3.4, 3.6):
    s.append(f'<path d="M{X0} {py(v)}h-5" stroke="{INK}"/>'
             f'<text x="{X0 - 9}" y="{py(v) + 4}" text-anchor="end">{v:.1f}</text>')
for e in range(1, 7):
    s.append(f'<path d="M{px(10 ** e)} {Y0}v5" stroke="{INK}"/>'
             f'<text x="{px(10 ** e) - 10}" y="{Y0 + 19}">10<tspan dy="-6" '
             f'font-size="9">{e}</tspan></text>')
s.append(f'<text x="{(X0 + X1) // 2}" y="{H - 4}" text-anchor="middle">number of samples N</text>')
s.append(f'<text x="18" y="{(Y0 + Y1) // 2}" text-anchor="middle" '
         f'transform="rotate(-90 18 {(Y0 + Y1) // 2})">estimate of π</text>')
pts = " ".join(f"{px(n)},{py(running[n - 1])}" for n in Ns)
s.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="1.5"/>')
for n in Ns:
    s.append(f'<circle cx="{px(n)}" cy="{py(running[n - 1])}" r="4" fill="{RED}"/>')
s.append(f'<text x="{px(10 ** 5)}" y="{py(3.55)}">band: π ± 1.64/√N</text>')
s.append(f'<text x="{px(10 ** 5)}" y="{py(pi) + 18}">π = 3.14159…</text>')
s.append(f'<circle cx="{px(10 ** 5) - 12}" cy="{py(3.45) - 4}" r="4" fill="{RED}"/>'
         f'<text x="{px(10 ** 5)}" y="{py(3.45)}">running estimate</text>')
s.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(s) + "\n")
for n in (10 ** 2, 10 ** 4, 10 ** 6):
    print(n, running[n - 1], sigma / sqrt(n))
