"""Stationary states of the quantum harmonic oscillator.

Left: the parabola, the equally spaced levels and the wave functions of n = 0..4; x in units of
x0 = sqrt(hbar/(m omega)), energy in units of hbar omega. Right: |psi_10|^2 and the density of a
classical oscillator of the same energy, 1 / (pi sqrt(A^2 - x^2)).
Used by content/quantum-mechanics/one-dimensional-problems/quantum-harmonic-oscillator.md.

Run: python figures/quantum-mechanics/one-dimensional-problems/harmonic-oscillator-states.py
"""

from math import exp, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 350
Y0, Y1 = 295, 30
STYLES = [(RED, ""), (BLUE, "7 3"), (GREEN, "2 3"), (INK, "9 3 2 3"), (RED, "4 2")]


def sub(s):
    """Unicode subscript."""
    return str(s).translate(str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉"))


def poly(points, style):
    """Polyline through pixel points."""
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="none" {style}/>'


def text(x, y, s, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" {extra}>{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       'stroke-linejoin="round">']


def psi(n, x):
    """Normalized eigenfunction, from the three-term recurrence of the Hermite functions."""
    a, b = 0.0, pi ** -0.25 * exp(-x * x / 2)
    for j in range(n):
        a, b = b, sqrt(2 / (j + 1)) * x * b - sqrt(j / (j + 1)) * a
    return b


def px(x):
    return 140 + x * 30


def ey(e):
    return Y0 - e / 5.3 * (Y0 - Y1)


# --- Left: potential, levels, wave functions ---
out.append(f'<path d="M{px(-4):.1f} {Y0}H{px(4):.1f}" stroke="{INK}"/>')
out.append(poly([(px(j / 10), ey(j * j / 200)) for j in range(-32, 33)], f'stroke="{INK}" stroke-width="1.5"'))
for n, (color, dash) in enumerate(STYLES):
    y, turn = ey(n + 0.5), sqrt(2 * n + 1)
    out.append(f'<path d="M{px(-turn):.1f} {y:.1f}H{px(turn):.1f}" stroke="{INK}" stroke-width="0.7"/>')
    pts = [(px(j / 12), y - 27 * psi(n, j / 12)) for j in range(-48, 49)]
    out.append(poly(pts, f'stroke="{color}" stroke-width="2"' + (f' stroke-dasharray="{dash}"' if dash else "")))
    out.append(text(px(4) + 6, y + 4, f'E{sub(n)} = {n}.5 ħω'))
for x in (-4, -2, 0, 2, 4):
    out.append(f'<path d="M{px(x):.1f} {Y0}v4" stroke="{INK}"/>' + text(px(x), Y0 + 18, str(x).replace("-", "−"), 'text-anchor="middle"'))
out.append(text(px(0), Y0 + 38, 'position x / x₀', 'text-anchor="middle"'))
out.append(text(px(0), 18, 'wave functions on their levels', 'text-anchor="middle"'))


# --- Right: n = 10 against the classical density ---
def qx(x):
    return 515 + x * 21


def dy(d):
    return Y0 - d / 0.36 * (Y0 - Y1 - 10)


AMP = sqrt(21)
out.append(f'<path d="M{qx(-6):.1f} {Y1 + 10}V{Y0}H{qx(6):.1f}" fill="none" stroke="{INK}"/>')
out.append(poly([(qx(j / 20), dy(psi(10, j / 20) ** 2)) for j in range(-120, 121)], f'stroke="{BLUE}" stroke-width="1.8"'))
cl = [AMP * sin(pi / 2 * j / 40) for j in range(-37, 38)]
out.append(poly([(qx(x), dy(1 / (pi * sqrt(AMP ** 2 - x * x)))) for x in cl if 1 / (pi * sqrt(AMP ** 2 - x * x)) < 0.35],
                f'stroke="{RED}" stroke-width="2.2" stroke-dasharray="7 3"'))
for s in (-1, 1):
    out.append(f'<path d="M{qx(s * AMP):.1f} {Y1 + 25}V{Y0}" stroke="{INK}" stroke-dasharray="1 3"/>')
for x in (-6, -3, 0, 3, 6):
    out.append(f'<path d="M{qx(x):.1f} {Y0}v4" stroke="{INK}"/>' + text(qx(x), Y0 + 18, str(x).replace("-", "−"), 'text-anchor="middle"'))
for d in (0.1, 0.2, 0.3):
    out.append(f'<path d="M{qx(-6):.1f} {dy(d):.1f}h-4" stroke="{INK}"/>' + text(qx(-6) - 7, dy(d) + 4, d, 'text-anchor="end"'))
out.append(text(515, Y0 + 38, 'position x / x₀', 'text-anchor="middle"'))
out.append(text(515, 18, 'probability density, n = 10', 'text-anchor="middle"'))
out.append(f'<path d="M462 72h24" stroke="{BLUE}" stroke-width="1.8"/>' + text(492, 76, "quantum"))
out.append(f'<path d="M462 92h24" stroke="{RED}" stroke-width="2.2" stroke-dasharray="7 3"/>' + text(492, 96, "classical"))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
