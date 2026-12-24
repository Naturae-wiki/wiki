"""Stationary-phase approximation of the Bessel function J0(x).

J0(x) = (1/2pi) * integral over 0..2pi of exp(i x cos theta) d theta, evaluated here by the
trapezoidal rule (very accurate for a periodic integrand). Its phase cos theta is stationary at
theta = 0 and theta = pi; adding the two Gaussian (Fresnel) contributions gives
J0(x) ~ sqrt(2 / (pi x)) cos(x - pi/4), drawn dashed. The lower panel shows the difference,
which shrinks roughly like x^(-3/2).
Used by content/analysis/complex-analysis/saddle-point-and-stationary-phase-methods.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/complex-analysis/stationary-phase-bessel.py
"""
from math import cos, pi, sqrt
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
THETA = np.linspace(0, 2 * pi, 400, endpoint=False)


def j0(x):
    """J0 from its integral representation (trapezoidal rule on a full period)."""
    return float(np.mean(np.cos(x * np.cos(THETA))))


def asym(x):
    return sqrt(2 / (pi * x)) * cos(x - pi / 4)


XMIN, XMAX = 0.0, 20.0
W, H = 640, 360
X0, X1 = 70, 610
TOP0, TOP1 = 230, 20        # upper panel rows for y = -0.5 ... 1.1
BOT0, BOT1 = 320, 260       # lower panel rows for difference -0.1 ... 0.1


def px(x):
    return round(X0 + (x - XMIN) / (XMAX - XMIN) * (X1 - X0))


def pt(y):
    y = min(max(y, -0.5), 1.1)
    return round(TOP0 - (y + 0.5) / 1.6 * (TOP0 - TOP1))


def pb(d):
    d = min(max(d, -0.1), 0.1)
    return round(BOT0 - (d + 0.1) / 0.2 * (BOT0 - BOT1))


xs = [XMIN + i * 0.1 for i in range(201)]
xa = [x for x in xs if x >= 0.6]
s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
# upper panel axes
s.append(f'<path d="M{X0} {TOP1}V{TOP0}H{X1}" fill="none" stroke="{INK}"/>')
s.append(f'<path d="M{X0} {pt(0)}H{X1}" stroke="{INK}" stroke-width="0.6"/>')
for v in (-0.4, 0.0, 0.4, 0.8):
    s.append(f'<path d="M{X0} {pt(v)}h-5" stroke="{INK}"/>'
             f'<text x="{X0 - 9}" y="{pt(v) + 4}" text-anchor="end">{v:.1f}</text>')
# lower panel axes
s.append(f'<path d="M{X0} {BOT1}V{BOT0}H{X1}" fill="none" stroke="{INK}"/>')
s.append(f'<path d="M{X0} {pb(0)}H{X1}" stroke="{INK}" stroke-width="0.6"/>')
for v in (-0.1, 0.1):
    s.append(f'<path d="M{X0} {pb(v)}h-5" stroke="{INK}"/>'
             f'<text x="{X0 - 9}" y="{pb(v) + 4}" text-anchor="end">{v:.1f}</text>')
for x in range(0, 21, 5):
    s.append(f'<path d="M{px(x)} {BOT0}v5" stroke="{INK}"/>'
             f'<text x="{px(x)}" y="{BOT0 + 19}" text-anchor="middle">{x}</text>')
s.append(f'<text x="{X1 - 4}" y="{BOT0 - 6}" text-anchor="end">x</text>')
s.append(f'<text x="{X1 - 4}" y="{BOT1 + 12}" text-anchor="end">difference J0 − approximation</text>')
# curves
exact = " ".join(f"{px(x)},{pt(j0(x))}" for x in xs)
approx = " ".join(f"{px(x)},{pt(asym(x))}" for x in xa)
diff = " ".join(f"{px(x)},{pb(j0(x) - asym(x))}" for x in xa)
s.append(f'<polyline points="{exact}" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
s.append(f'<polyline points="{approx}" fill="none" stroke="{RED}" stroke-width="1.8" stroke-dasharray="6 4"/>')
s.append(f'<polyline points="{diff}" fill="none" stroke="{GREEN}" stroke-width="1.6"/>')
for x in (2, 5, 10, 20):
    s.append(f'<circle cx="{px(x)}" cy="{pt(j0(x))}" r="4" fill="{BLUE}"/>')
# legend
s.append(f'<path d="M380 40h34" stroke="{BLUE}" stroke-width="2.2"/><circle cx="397" cy="40" r="4" fill="{BLUE}"/>'
         f'<text x="422" y="44">J0(x), exact</text>')
s.append(f'<path d="M380 62h34" stroke="{RED}" stroke-width="1.8" stroke-dasharray="6 4"/>'
         f'<text x="422" y="66">√(2/πx) cos(x − π/4)</text>')
s.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(s) + "\n")
for x in (2, 5, 10, 20):
    print(x, round(j0(x), 5), round(asym(x), 5))
