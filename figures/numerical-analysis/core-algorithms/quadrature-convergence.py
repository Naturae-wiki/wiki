"""Convergence of three quadrature rules for the integral of eˣ from 0 to 1 (exact value e − 1).

Absolute error against the number of function evaluations, on logarithmic axes: composite
trapezoid and Simpson rules with N = 2, 4, ..., 64 intervals (N + 1 evaluations), and
Gauss–Legendre rules with 1 to 5 nodes (nodes and weights from the Golub–Welsch eigenvalue
method, computed here with numpy). Trapezoid and Simpson fall as h² and h⁴ (slopes −2 and −4).
Used by content/numerical-analysis/core-algorithms/numerical-quadrature.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/numerical-analysis/core-algorithms/quadrature-convergence.py
"""
from math import e, exp, log10
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 600, 380
X0, X1, YB, YT = 80, 570, 320, 24
LX0, LX1 = 0.0, 2.0        # log10 of evaluations: 1 to 100
LY0, LY1 = -13.0, 0.0      # log10 of error: 1e-13 to 1
EXACT = e - 1


def trap(N):
    h = 1 / N
    return h * (sum(exp(i * h) for i in range(1, N)) + (1 + e) / 2)


def simpson(N):
    h = 1 / N
    return h / 3 * sum((1 if i in (0, N) else 4 if i % 2 else 2) * exp(i * h) for i in range(N + 1))


def gauss(n):
    """Gauss–Legendre on [0, 1] via the Jacobi matrix (Golub–Welsch)."""
    k = np.arange(1, n)
    J = np.diag(k / np.sqrt(4 * k * k - 1), 1)
    t, V = np.linalg.eigh(J + J.T)
    w = 2 * V[0] ** 2
    return float(0.5 * np.sum(w * np.exp(0.5 * t + 0.5)))


series = [
    ("trapezoid", RED, "7 4", "circle", [(N + 1, abs(trap(N) - EXACT)) for N in (2, 4, 8, 16, 32, 64)]),
    ("Simpson", BLUE, "2 3", "square", [(N + 1, abs(simpson(N) - EXACT)) for N in (2, 4, 8, 16, 32, 64)]),
    ("Gauss–Legendre", GREEN, "", "triangle", [(n, abs(gauss(n) - EXACT)) for n in range(1, 6)]),
]


def px(n):
    return round(X0 + (log10(n) - LX0) / (LX1 - LX0) * (X1 - X0))


def py(err):
    return round(YB - (log10(err) - LY0) / (LY1 - LY0) * (YB - YT))


def marker(kind, x, y, col):
    if kind == "circle":
        return f'<circle cx="{x}" cy="{y}" r="4.5" fill="{col}"/>'
    if kind == "square":
        return f'<rect x="{x - 4}" y="{y - 4}" width="8" height="8" fill="{col}"/>'
    return f'<polygon points="{x},{y - 6} {x - 5},{y + 4} {x + 5},{y + 4}" fill="{col}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
grid = "".join(f"M{X0} {py(10.0 ** k)}H{X1}" for k in range(-12, 1, 2))
out.append(f'<path d="{grid}" stroke="#e2ddd4"/>')
ticks = "".join(f"M{px(n)} {YB}v5" for n in (1, 2, 5, 10, 20, 50, 100))
ticks += "".join(f"M{X0} {py(10.0 ** k)}h-5" for k in range(-12, 1, 2))
out.append(f'<path d="M{X0} {YT}V{YB}H{X1}{ticks}" stroke="{INK}" fill="none"/>')
for n in (1, 2, 5, 10, 20, 50, 100):
    out.append(f'<text x="{px(n) - 4 * len(str(n))}" y="{YB + 20}">{n}</text>')
for k in range(-12, 1, 2):
    lab = "1" if k == 0 else f"10<tspan dy='-6' font-size='10'>{str(k).replace('-', '−')}</tspan>"
    out.append(f'<text x="{X0 - 44}" y="{py(10.0 ** k) + 4}">{lab}</text>')
out.append(f'<text x="{(X0 + X1) // 2 - 110}" y="{YB + 46}">number of function evaluations</text>')
out.append(f'<text transform="translate(22 {(YB + YT) // 2 + 50}) rotate(-90)">absolute error</text>')

for name, col, dash, kind, pts in series:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    s = " ".join(f"{px(n)},{py(err)}" for n, err in pts)
    out.append(f'<polyline points="{s}" fill="none" stroke="{col}" stroke-width="2"{d}/>')
    for n, err in pts:
        out.append(marker(kind, px(n), py(err), col))

# labels at the end of each curve
(n, err) = series[0][4][-1]
out.append(f'<text x="{px(n) - 160}" y="{py(err) + 28}" fill="{RED}">trapezoid, slope −2</text>')
(n, err) = series[1][4][-1]
out.append(f'<text x="{px(n) - 136}" y="{py(err) + 22}" fill="{BLUE}">Simpson, slope −4</text>')
(n, err) = series[2][4][-1]
out.append(f'<text x="{px(n) + 10}" y="{py(err) + 4}" fill="{GREEN}">Gauss–Legendre</text>')
out.append(f'<text x="{X1 - 220}" y="{YT + 16}">∫₀¹ eˣ d<tspan font-style="italic">x</tspan> = e − 1</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
for name, *_, pts in series:
    print(name, ", ".join(f"{n}: {err:.2e}" for n, err in pts))
