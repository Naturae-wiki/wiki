"""Stationary states of an electron in an infinite square well of width 1 nm.

Left: the levels E_n = n^2 h^2 / (8 m L^2) in eV with the wave function of each state drawn on its
level. Right: the probability densities |psi_n|^2 in units of 1/L, with the classical value 1/L.
Used by content/quantum-mechanics/one-dimensional-problems/infinite-square-well.md.

Run: python figures/quantum-mechanics/one-dimensional-problems/infinite-square-well-states.py
"""

from math import pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 350
E1 = 0.37603                 # eV, ground state for L = 1 nm
XL, XR, Y0, Y1 = 70, 290, 300, 30   # left panel: walls, zero of energy, top
E_MAX = 6.9
STATES = [(1, RED, ""), (2, BLUE, "7 3"), (3, GREEN, "2 3"), (4, INK, "9 3 2 3")]


def sub(s):
    """Unicode subscript (no tspan: it breaks centred text in some renderers)."""
    return str(s).translate(str.maketrans("0123456789n", "₀₁₂₃₄₅₆₇₈₉ₙ"))


def poly(points, style):
    """Polyline through pixel points."""
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="none" {style}/>'


def text(x, y, s, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" {extra}>{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       'stroke-linejoin="round">']


def ey(e):
    return Y0 - e / E_MAX * (Y0 - Y1)


# --- Left: levels and wave functions ---
for x in (XL - 16, XR):
    out.append(f'<rect x="{x}" y="{Y1}" width="16" height="{Y0 - Y1}" fill="{INK}" opacity="0.18"/>')
out.append(f'<path d="M{XL} {Y1}V{Y0}H{XR}V{Y1}" fill="none" stroke="{INK}" stroke-width="2"/>')
for n, color, dash in STATES:
    y = ey(n * n * E1)
    out.append(f'<path d="M{XL} {y:.1f}H{XR}" stroke="{INK}" stroke-width="0.7"/>')
    pts = [(XL + (XR - XL) * i / 60, y - 15 * sin(n * pi * i / 60)) for i in range(61)]
    out.append(poly(pts, f'stroke="{color}" stroke-width="2"' + (f' stroke-dasharray="{dash}"' if dash else "")))
    out.append(text(XR + 21, y + 4, f'E{sub(n)} = {n * n * E1:.2f} eV'))
out.append(text(XL, Y0 + 18, "0", 'text-anchor="middle"'))
out.append(text(XR, Y0 + 18, "L", 'text-anchor="middle"'))
out.append(text((XL + XR) / 2, Y0 + 34, 'position x', 'text-anchor="middle"'))
out.append(text((XL + XR) / 2, 18, 'wave functions ψₙ(x) on their levels', 'text-anchor="middle"'))
out.append(f'<text transform="translate(40 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">energy</text>')

# --- Right: densities, one strip per state ---
A, B = 440, 630
out.append(text((A + B) / 2, 18, 'probability density |ψₙ|²', 'text-anchor="middle"'))
for n, color, dash in STATES:
    base = Y0 - (n - 1) * 69
    out.append(f'<path d="M{A} {base - 54}V{base}H{B}V{base - 54}" fill="none" stroke="{INK}"/>')
    out.append(f'<path d="M{A} {base - 25}H{B}" stroke="{INK}" stroke-width="0.8" stroke-dasharray="1 3"/>')
    pts = [(A + (B - A) * i / 80, base - 50 * sin(n * pi * i / 80) ** 2) for i in range(81)]
    out.append(poly(pts, f'stroke="{color}" stroke-width="2"' + (f' stroke-dasharray="{dash}"' if dash else "")))
    out.append(text(A - 8, base - 40, f'n = {n}', 'text-anchor="end"'))
    out.append(text(A - 8, base - 21, '1/L', 'text-anchor="end" font-size="10"'))
out.append(text(A, Y0 + 18, "0", 'text-anchor="middle"'))
out.append(text(B, Y0 + 18, "L", 'text-anchor="middle"'))
out.append(text((A + B) / 2, Y0 + 34, "dotted: classical average 1/L", 'text-anchor="middle"'))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
