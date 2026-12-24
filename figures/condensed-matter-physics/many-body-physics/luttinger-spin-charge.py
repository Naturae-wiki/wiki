"""Spin and charge in a one-dimensional gas of spin-1/2 fermions with contact repulsion.

Left: velocities of charge and spin waves against gamma = m g/(hbar^2 n), from the exact Bethe-ansatz
integral equations of the Yang-Gaudin model (solid, dashed) and from the density-wave formula of the page
(dotted). Right: charge and spin densities after adding a right-moving electron, for gamma = 5.
Used by content/condensed-matter-physics/many-body-physics/luttinger-liquids.md.

Writes a small hand-built SVG next to this script.
Run: python figures/condensed-matter-physics/many-body-physics/luttinger-spin-charge.py
"""
from math import exp, pi, sqrt
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 340
Y0 = 270


def solve(big_q, m=60):
    """gamma, v_c/v_F, v_s/v_F for coupling c = 1 and Fermi point big_q (hbar = 2m = 1)."""
    x, w = np.polynomial.legendre.leggauss(m)
    k, w = big_q * x, big_q * w
    om, ow = np.polynomial.legendre.leggauss(160)
    om, ow = 20 * (om + 1), 20 * ow
    kern = lambda d: np.cos(d[..., None] * om) @ (ow / (1 + np.exp(om))) / pi
    a = np.eye(m) - kern(k[:, None] - k[None]) * w
    rho = np.linalg.solve(a, np.full(m, 1 / (2 * pi)))
    de = np.linalg.solve(a, 2 * k)
    end = kern(big_q - k) * w
    n = (rho * w).sum()
    vc = (2 * big_q + end @ de) / (2 * pi * (1 / (2 * pi) + end @ rho))
    s = np.exp(pi * k) * w
    vs = s @ de / (2 * pi * (s @ rho))
    return 1 / n, vc / (pi * n), vs / (pi * n)


def at(gamma):
    return solve(brentq(lambda q: solve(q)[0] - gamma, .1, 5, xtol=1e-9))


g5, VC, VS = at(5.0)
K = 1 / VC
print("gamma 5:", VC, VS, "K_c", K, "fractions", (1 + K) / 2, (1 - K) / 2, "alpha", (K + 1 / K - 2) / 4)


def px(g):
    return 50 + g / 10 * 265


def py(v):
    return Y0 - v / 1.8 * 225


def qx(x):
    return 385 + (x + 5) / 15 * 280


def poly(pts, color, w=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return ('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
            + f'" stroke="{color}" stroke-width="{w}"{d}/>')


def t(x, y, s, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" {extra}>{s}</text>'


MID, END = 'text-anchor="middle"', 'text-anchor="end"'
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<g fill="none" stroke="{INK}">']
o.append(f'<path d="M{px(0):.1f} {py(1.8):.1f}V{Y0}H{px(10):.1f}'
         + "".join(f"M{px(g):.1f} {Y0}v4" for g in range(0, 11, 2))
         + "".join(f"M{px(0):.1f} {py(v / 2):.1f}h-4" for v in range(4)) + '"/>')
o.append(f'<path d="M{px(0):.1f} {py(1):.1f}H{px(10):.1f}" stroke-width=".6"/>')
ex = [(0, 1, 1)] + [solve(q) for q in (8, 5, 3, 2, 1.4, 1, .75, .6, .5, .42, .36, .32)] + [at(10)]
o.append(poly([(px(g), py(a)) for g, a, b in ex], RED, 2.3))
o.append(poly([(px(g), py(b)) for g, a, b in ex], BLUE, 2.3, "7 4"))
lin = [10 * i / 40 for i in range(41)]
o.append(poly([(px(g), py(sqrt(1 + 2 * g / pi ** 2))) for g in lin], INK, 1.4, "1.5 3"))
gm = pi ** 2 / 2
o.append(poly([(px(g), py(sqrt(max(0, 1 - 2 * g / pi ** 2)))) for g in [gm * (1 - (1 - i / 30) ** 2) for i in range(31)]], INK, 1.4, "1.5 3"))
S = .55
xs = [-5 + 15 * i / 150 for i in range(151)]
gau = lambda x: exp(-x * x / (2 * S * S))
for tm, base in ((0, 98), (3, 184), (6, 270)):
    o.append(f'<path d="M{qx(-5):.1f} {base}H{qx(10):.1f}" stroke-width=".8"/>')
    o.append(poly([(qx(x), base - 52 * ((1 + K) / 2 * gau(x - VC * tm) + (1 - K) / 2 * gau(x + VC * tm))) for x in xs], RED, 2.1))
    o.append(poly([(qx(x), base - 52 * gau(x - VS * tm)) for x in xs], BLUE, 2, "6 3"))
o.append(f'<path d="M{qx(0):.1f} 98V{Y0}" stroke-width=".8" stroke-dasharray="3 4"/>')
o.append(f'<path d="' + "".join(f"M{qx(x):.1f} {Y0}v4" for x in (-5, 0, 5, 10)) + '"/>')
o.append("</g>")
for g in range(0, 11, 2):
    o.append(t(px(g), Y0 + 18, g, MID))
for v, s in ((0, "0"), (.5, "0.5"), (1, "1"), (1.5, "1.5")):
    o.append(t(px(0) - 8, py(v) + 4, s, END))
for x, s in ((-5, "−5"), (0, "0"), (5, "5"), (10, "10")):
    o.append(t(qx(x), Y0 + 18, s, MID))
o.append(t(px(5), 24, "velocity / Fermi velocity", MID))
o.append(t(qx(2.5), 24, "density of an added electron", MID))
o.append(t(px(5), Y0 + 42, "interaction strength γ", MID))
o.append(t(qx(2.5), Y0 + 42, "position x (units in which the Fermi velocity is 1)", MID))
o.append(t(px(7.2), py(1.38), "charge", f'fill="{RED}"'))
o.append(t(px(7.2), py(.62), "spin", f'fill="{BLUE}"'))
o.append(t(px(.8), py(.18), "density-wave"))
o.append(t(px(.8), py(.18) + 15, "formula (dotted)"))
o.append(t(qx(10), 72, "t = 0", END))
o.append(t(qx(10), 158, "t = 3", END))
o.append(t(qx(-4.9), 244, "t = 6"))
o.append(t(qx(6 * VC), 222, "charge", f'fill="{RED}" ' + MID))
o.append(t(qx(6 * VS) - 2, 212, "spin", f'fill="{BLUE}" ' + MID))
o.append(t(qx(-3 * VC), 168, "14 %", f'fill="{RED}" ' + MID))
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
