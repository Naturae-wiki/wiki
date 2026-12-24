"""Planck's radiation law between its two classical-looking limits.

Energy density per unit frequency in units of 8 pi (kT)^3 / (h^2 c^3), against x = h nu / (k T):
Planck x^3/(e^x - 1), Wien x^3 e^-x, Rayleigh x^2.
Used by content/history-and-philosophy-of-physics/history-of-physics/birth-of-modern-physics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/history-and-philosophy-of-physics/history-of-physics/planck-wien-rayleigh.py
"""
from math import exp, expm1
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 620, 330
X0, X1, Y0, Y1 = 60, 600, 280, 20
XM, YM = 10, 2.0


def px(x):
    return X0 + x / XM * (X1 - X0)


def py(y):
    return Y0 - y / YM * (Y0 - Y1)


def curve(f, a, b, style, n=80):
    pts = [(a + (b - a) * i / n) for i in range(n + 1)]
    return '<path d="M' + "L".join(f"{px(x):.1f} {py(f(x)):.1f}" for x in pts) + f'" fill="none" {style}/>'


def planck(x):
    return x**3 / expm1(x) if x else 0


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>']
for x in range(0, 11, 2):
    o.append(f'<path d="M{px(x):.1f} {Y0}v5" stroke="{INK}"/><text x="{px(x):.1f}" y="{Y0 + 19}" text-anchor="middle">{x}</text>')
for y in (0, 0.5, 1, 1.5, 2):
    o.append(f'<path d="M{X0} {py(y):.1f}h-5" stroke="{INK}"/><text x="{X0 - 9}" y="{py(y) + 4:.1f}" text-anchor="end">{y:g}</text>')
o.append(curve(lambda x: x * x, 0, 2**0.5, f'stroke="{GREEN}" stroke-width="2" stroke-dasharray="2 4"'))
o.append(curve(lambda x: x**3 * exp(-x), 0, 10, f'stroke="{BLUE}" stroke-width="2" stroke-dasharray="8 4"'))
o.append(curve(planck, 0, 10, f'stroke="{RED}" stroke-width="2.4"'))
KEY = [(GREEN, 'stroke-width="2" stroke-dasharray="2 4"', "Rayleigh: right only at low frequency"),
       (RED, 'stroke-width="2.4"', "Planck: whole range"),
       (BLUE, 'stroke-width="2" stroke-dasharray="8 4"', "Wien: right only at high frequency")]
for i, (color, style, label) in enumerate(KEY):
    y = 36 + 20 * i
    o.append(f'<path d="M312 {y}h34" stroke="{color}" {style}/><text x="354" y="{y + 4}">{label}</text>')
o.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 40}" text-anchor="middle">frequency, as hν / kT</text>')
o.append(f'<text transform="translate(18 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">energy density (scaled)</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
