"""Levels of supersymmetric quantum mechanics, H = p^2/2 + W'^2/2 -/+ W''/2 (hbar = m = 1).

Left: W' = x^3, unbroken. Right: W' = x^2, broken. Energies by finite differences on 2401 points.
Used by content/quantum-field-theory/frontiers/supersymmetry.md.

Run: python figures/quantum-field-theory/frontiers/supersymmetric-levels.py
"""
from pathlib import Path

import numpy as np
from scipy.linalg import eigh_tridiagonal

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 660, 300
Y0, Y1, E_MAX = 262, 40, 6.6


def levels(w1, w2, sign):
    x = np.linspace(-6, 6, 2401)
    h = x[1] - x[0]
    v = 0.5 * w1(x) ** 2 + sign * 0.5 * w2(x)
    e = eigh_tridiagonal(1 / h**2 + v, np.full(len(x) - 1, -0.5 / h**2), select="i", select_range=(0, 5))[0]
    return [abs(round(float(a), 3)) for a in e if a < E_MAX]


def y(e):
    return Y0 - e / E_MAX * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
cases = [(60, "W′ = x³: unbroken", lambda x: x**3, lambda x: 3 * x**2),
         (380, "W′ = x²: broken", lambda x: x**2, lambda x: 2 * x)]
for x0, title, w1, w2 in cases:
    ticks = "".join(f"M{x0} {y(e):.1f}h-4" for e in range(7))
    out.append(f'<path d="M{x0} {Y1 - 8}V{Y0 + 6}{ticks}" fill="none" stroke="{INK}"/>')
    out.append(f'<path d="M{x0} {Y0}h240" stroke="{INK}" stroke-dasharray="1 4"/>')
    for e in range(7):
        out.append(f'<text x="{x0 - 8}" y="{y(e) + 4:.1f}" text-anchor="end">{e}</text>')
    for xc, sign, color, dash, name in ((x0 + 60, -1, RED, "", "boson"), (x0 + 175, 1, BLUE, ' stroke-dasharray="8 4"', "fermion")):
        out.append(f'<text x="{xc}" y="{Y0 + 24}" text-anchor="middle" fill="{color}">{name}</text>')
        for e in levels(w1, w2, sign):
            out.append(f'<path d="M{xc - 35} {y(e):.1f}h70" stroke="{color}" stroke-width="2.5"{dash}/>')
            if sign < 0:
                out.append(f'<text x="{xc + 57}" y="{y(e) + (-5 if e == 0 else 4):.1f}" text-anchor="middle">{e:.2f}</text>')
    out.append(f'<text x="{x0 + 118}" y="20" text-anchor="middle">{title}</text>')
    out.append(f'<text transform="translate({x0 - 32} {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">energy</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
