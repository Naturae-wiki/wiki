"""How soft transverse modes weaken order in O(n) models.

Left: mean square angle of the spins away from the ordering direction, per transverse component and in
units of k_B T / J, in the low-temperature (spin-wave) approximation on periodic lattices of side L in
one, two and three dimensions. It is the lattice sum (1/N) sum_k 1/[2 sum_mu (1 - cos k_mu)] without k = 0.
Right: exact correlation length of the infinite chain for n = 1, 2, 3, from the nearest-neighbour
correlation I_{n/2}(K) / I_{n/2-1}(K) with K = J / (k_B T).
Used by content/statistical-mechanics/critical-phenomena/on-models.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/critical-phenomena/on-model-soft-modes.py
"""
from math import log, log10, tanh
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 310
Y0, Y1 = 252, 24
A, B, PW = 50, 402, 262
SIDES = (4, 8, 16, 32, 64, 128)


def fluctuation(side, d):
    """Mean square angle divided by k_B T / J."""
    e = 2 - 2 * np.cos(2 * np.pi * np.arange(side) / side)
    total = sum(np.meshgrid(*[e] * d, indexing="ij")).ravel()
    return float((1 / total[1:]).sum()) / side**d


def bessel_ratio(K):
    """I_1(K) / I_0(K), from the integral representation of the Bessel functions."""
    a = (np.arange(2000) + .5) * np.pi / 2000
    w = np.exp(K * (np.cos(a) - 1))
    return float((w * np.cos(a)).sum() / w.sum())


CHAINS = [(1, lambda K: tanh(K), RED, "7 4"),
          (2, bessel_ratio, GREEN, "2 3"),
          (3, lambda K: 1 / tanh(K) - 1 / K, BLUE, "")]


def xa(s): return A + 12 + log10(s / 4) / log10(32) * (PW - 24)
def ya(v): return Y0 - v / 1.5 * (Y0 - Y1)
def xb(K): return B + K / 10 * PW
def yb(v): return Y0 - log10(v / .1) / 4 * (Y0 - Y1)


def line(pts, color, dash="", width=2.0):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def mark(d, x, y, color):
    if d == 1:
        return f'<rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" fill="{color}"/>'
    if d == 2:
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.3" fill="{color}"/>'
    return f'<path d="M{x:.1f} {y - 5:.1f}l5 8.6h-10z" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
path = f"M{A} {Y1}V{Y0}h{PW}M{B} {Y1}V{Y0}h{PW}"
path += "".join(f"M{xa(s):.1f} {Y0}v5" for s in SIDES) + "".join(f"M{A} {ya(v):.1f}h-5" for v in (0, .5, 1, 1.5))
path += "".join(f"M{xb(K):.1f} {Y0}v5" for K in range(0, 11, 2)) + "".join(f"M{B} {yb(10.**k):.1f}h-5" for k in range(-1, 4))
out.append(f'<path d="{path}" fill="none" stroke="{INK}"/>')

for d, color, dash in ((1, RED, "7 4"), (2, GREEN, "2 3"), (3, BLUE, "")):
    values = [(s, fluctuation(s, d)) for s in SIDES]
    print(f"d = {d}:", ", ".join(f"L = {s}: {v:.4f}" for s, v in values))
    pts = [(xa(s), ya(v)) for s, v in values if v < 1.5]
    if d == 1:              # smooth line L/12 - 1/(12 L), the exact sum for a ring, up to the top edge
        smooth = [4 * 1.12**i for i in range(14)]
        out.append(line([(xa(s), ya((s - 1 / s) / 12)) for s in smooth if s < 18.1], color, dash))
    else:
        out.append(line(pts, color, dash))
    out += [mark(d, x, y, color) for x, y in pts]

for n, f, color, dash in CHAINS:
    pts = [(K / 10, -1 / log(f(K / 10))) for K in range(3, 101)]
    out.append(line([(xb(K), yb(v)) for K, v in pts if .1 < v < 1000], color, dash))
    print(f"n = {n}: correlation length at K = 5: {-1 / log(f(5)):.4g}, at K = 10: {-1 / log(f(10)):.4g}")

for x, y, s, c in ((xa(17.5), ya(1.33), "d = 1", RED), (xa(40), ya(.86), "d = 2", GREEN), (xa(40), ya(.31), "d = 3", BLUE),
                   (xb(4.05), yb(420), "n = 1 (Ising)", RED), (xb(5.4), yb(17), "n = 2 (XY)", GREEN),
                   (xb(5.4), yb(2.1), "n = 3 (Heisenberg)", BLUE)):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{c}">{s}</text>')
out.append('<g text-anchor="middle">')
out += [f'<text x="{xa(s):.1f}" y="{Y0 + 18}">{s}</text>' for s in SIDES]
out += [f'<text x="{xb(K):.1f}" y="{Y0 + 18}">{K}</text>' for K in range(0, 11, 2)]
out.append(f'<text x="{A + PW / 2}" y="{Y0 + 42}">side L of the lattice, in spacings</text>')
out.append(f'<text x="{B + 70}" y="{Y0 + 42}" text-anchor="start">coupling J / k<tspan dy="3" font-size="9">B</tspan><tspan dy="-3">T</tspan></text>')
out.append(f'<text transform="translate(14 {(Y0 + Y1) / 2 + 105}) rotate(-90)" text-anchor="start">mean square angle × J / k<tspan dy="3" font-size="9">B</tspan><tspan dy="-3">T</tspan></text>')
out.append(f'<text transform="translate(354 {(Y0 + Y1) / 2}) rotate(-90)">correlation length of the chain</text></g>')
out.append('<g text-anchor="end">')
out += [f'<text x="{A - 8}" y="{ya(v) + 4:.1f}">{v:g}</text>' for v in (0, .5, 1, 1.5)]
out += [f'<text x="{B - 8}" y="{yb(10.**k) + 4:.1f}">{10.**k:g}</text>' for k in range(-1, 4)]
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
