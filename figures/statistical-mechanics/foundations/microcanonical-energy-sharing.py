"""How equal weights for the whole system give unequal weights for the energy of one part.

Left: three oscillators sharing three quanta; the 10 equally likely microstates are enumerated and
sorted by the number of quanta in the first oscillator. Right: probability density of the kinetic
energy of one atom of a microcanonical ideal gas of N atoms, for N = 2, 5 and infinity.
Used by content/statistical-mechanics/foundations/microcanonical-ensemble.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/foundations/microcanonical-energy-sharing.py
"""
from itertools import product
from math import cos, exp, gamma, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 310
Y0, Y1 = 250, 36
X0, X1 = 370, 662       # right plot
U_MAX, P_MAX = 4.0, 0.8


def density(u, n):
    """Density of u = energy of one atom / mean energy per atom, for n atoms (None: infinite)."""
    if n is None:
        return 2 / sqrt(pi) * 1.5 ** 1.5 * sqrt(u) * exp(-1.5 * u)
    if u >= n:
        return 0.0
    a, b = 1.5, 1.5 * (n - 1)
    x = u / n
    return gamma(a + b) / gamma(a) / gamma(b) * x ** (a - 1) * (1 - x) ** (b - 1) / n


def ux(u):
    return X0 + u / U_MAX * (X1 - X0)


def py(p):
    return Y0 - p / P_MAX * (Y0 - Y1)


states = [s for s in product(range(4), repeat=3) if sum(s) == 3]
columns = [[s for s in states if s[0] == j] for j in range(4)]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']
# --- Left: the ten microstates, stacked ---
out.append(f'<path d="M20 {Y0}H296" fill="none" stroke="{INK}"/>')
out.append('<g text-anchor="middle">')
for j, col in enumerate(columns):
    x = 24 + 68 * j
    for i, s in enumerate(col):
        y = Y0 - 40 * (i + 1)
        out.append(f'<rect x="{x}" y="{y + 3}" width="60" height="34" fill="#fff" '
                   f'stroke="{BLUE}" stroke-width="1.5"/>')
        out.append(f'<text x="{x + 14}" y="{y + 25}" font-weight="bold" fill="{RED}">{s[0]}</text>')
        out.append(f'<text x="{x + 30}" y="{y + 25}">{s[1]}</text>')
        out.append(f'<text x="{x + 46}" y="{y + 25}">{s[2]}</text>')
    out.append(f'<text x="{x + 30}" y="{Y0 - 40 * len(col) - 6}">{len(col)}/{len(states)}</text>')
    out.append(f'<text x="{x + 30}" y="{Y0 + 17}">{j}</text>')
out.append(f'<text x="158" y="{Y0 + 38}">quanta in the first oscillator</text>')
out.append('<text x="158" y="20">10 equally likely microstates</text>')
# --- Right: one atom of a gas ---
out.append(f'<text x="{(X0 + X1) / 2}" y="20">one atom of an ideal gas</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 38}">ε / mean energy per atom</text>')
out.append(f'<text transform="translate(330 {(Y0 + Y1) / 2}) rotate(-90)">'
           f'probability density</text>')
for u in range(5):
    out.append(f'<text x="{ux(u):.1f}" y="{Y0 + 17}">{u}</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for p in (0, 0.2, 0.4, 0.6, 0.8):
    out.append(f'<text x="{X0 - 8}" y="{py(p) + 4:.1f}">{p:g}</text>')
out.append("</g>")
out.append(f'<g fill="none" stroke="{INK}"><path d="M{X0} {Y1}V{Y0}H{X1}'
           + "".join(f"M{ux(u):.1f} {Y0}v4" for u in range(5))
           + "".join(f"M{X0} {py(p):.1f}h-4" for p in (0, 0.2, 0.4, 0.6, 0.8)) + '"/>')
for i, (n, color, dash, label) in enumerate(((2, GREEN, "2 4", "= 2"), (5, BLUE, "8 4", "= 5"),
                                             (None, RED, "", "→ ∞"))):
    us = [U_MAX * (k / 90) ** 1.5 for k in range(91)]
    if n == 2:  # end the curve exactly at the largest possible energy, u = 2
        us = [1 - cos(pi * k / 60) for k in range(61)]
    pts = " ".join(f"{ux(u):.1f},{py(density(u, n)):.1f}" for u in us)
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2"{style}/>')
    y = 62 + 20 * i
    out.append(f'<path d="M560 {y - 4}h32" stroke="{color}" stroke-width="2"{style}/>')
    out.append(f'<text x="600" y="{y}" stroke="none" fill="{INK}">N {label}</text>')
out.append("</g>")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
