"""Instantons of the double well V = (lambda / 4)(q^2 - v^2)^2 for a particle of unit mass.

Left: a history q(tau) in imaginary time made of four well-separated instantons and
anti-instantons, each a tanh of width about 1/omega. Right: splitting of the two lowest energy
levels in units of omega against the action S = omega^3 / (3 lambda) of one instanton: the formula
2 sqrt(6 S / pi) exp(-S) (line) and the numerical diagonalization of the Hamiltonian (circles).
Used by content/quantum-field-theory/non-perturbative-solutions/instantons.md.

Writes a small hand-built SVG next to this script; needs numpy and scipy for the levels.
Run: python figures/quantum-field-theory/non-perturbative-solutions/instanton-tunnelling.py
"""
from math import exp, log10, pi, sqrt, tanh
from pathlib import Path

import numpy as np
from scipy.linalg import eigvalsh

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 680, 300
LX0, LX1, LY, LS = 55, 330, 140, 75        # left: columns of omega tau = 0, 80; row of q = 0
RX0, RX1, RY0, RY1 = 425, 660, 250, 30     # right: S from 0 to 13, log10 from -5 to 0
CENTRES = (12, 31, 40, 63)
T_MAX, S_MAX = 80, 13


def history(t):
    q = -1.0
    for c in CENTRES:
        q *= -tanh((t - c) / 2)
    return q


def splitting(S):
    """E1 - E0 for omega = 1, by diagonalization on a grid (sinc basis)."""
    lam = 1 / (3 * S)
    v = 1 / sqrt(2 * lam)
    n = 240
    x = np.linspace(-v - 7, v + 7, n)
    h = x[1] - x[0]
    d = np.subtract.outer(np.arange(n), np.arange(n)).astype(float)
    np.fill_diagonal(d, 1)
    kin = (-1.0) ** d / (h * d) ** 2
    np.fill_diagonal(kin, pi ** 2 / 6 / h ** 2)
    e = eigvalsh(kin + np.diag(lam / 4 * (x * x - v * v) ** 2), subset_by_index=[0, 1])
    return e[1] - e[0]


def formula(S):
    return 2 * sqrt(6 * S / pi) * exp(-S)


def tx(t):
    return LX0 + t / T_MAX * (LX1 - LX0)


def sx(S):
    return RX0 + S / S_MAX * (RX1 - RX0)


def ly(e):
    return RY0 + (log10(e) + 5) / 5 * (RY1 - RY0)


def it(s):
    """Symbols stay upright: some renderers misplace tspans in centred text."""
    return s


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<g fill="none" stroke="{INK}"><path d="M{LX0} 30V250H{LX1}"/>',
     '<path d="' + "".join(f"M{LX0} {LY - LS * q}h-4" for q in (-1, 0, 1)) +
     "".join(f"M{tx(t):.1f} 250v4" for t in (0, 20, 40, 60, 80)) + '"/>',
     f'<path d="M{LX0} {LY - LS}H{LX1}M{LX0} {LY + LS}H{LX1}" stroke-dasharray="2 4"/>',
     f'<path d="M{RX0} {RY1}V{RY0}H{RX1}' + "".join(f"M{RX0} {ly(10.0 ** k):.1f}h-4" for k in range(-5, 1)) +
     "".join(f"M{sx(s):.1f} {RY0}v4" for s in (0, 4, 8, 12)) + '"/></g>']
pts = " ".join(f"{tx(t / 2):.1f},{LY - LS * history(t / 2):.1f}" for t in range(2 * T_MAX + 1))
o.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
for i, c in enumerate(CENTRES):
    o.append(f'<text x="{tx(c):.1f}" y="{LY - LS - 12}" text-anchor="middle" fill="{BLUE if i % 2 == 0 else RED}">{"I" if i % 2 == 0 else "A"}</text>')
curve = " ".join(f"{sx(s / 10):.1f},{ly(formula(s / 10)):.1f}" for s in range(20, 131, 5))
o.append(f'<polyline points="{curve}" fill="none" stroke="{RED}" stroke-width="2"/>')
for S in range(2, 13):
    e = splitting(S)
    if S == 10:
        assert abs(e / formula(S) - 0.894) < 1e-3
    o.append(f'<circle cx="{sx(S):.1f}" cy="{ly(e):.1f}" r="4" fill="white" stroke="{BLUE}" stroke-width="2"/>')
o.append('<g text-anchor="middle">')
for t in (0, 20, 40, 60, 80):
    o.append(f'<text x="{tx(t):.1f}" y="268">{t}</text>')
for s in (0, 4, 8, 12):
    o.append(f'<text x="{sx(s):.1f}" y="268">{s}</text>')
o.append(f'<text x="{(LX0 + LX1) / 2}" y="290">imaginary time {it("ωτ")}</text>')
o.append(f'<text x="{(RX0 + RX1) / 2}" y="290">action of one instanton, {it("S")}</text>')
o.append(f'<text transform="translate(16 {LY}) rotate(-90)">position {it("q")} / {it("v")}</text>')
o.append(f'<text transform="translate(376 {LY}) rotate(-90)">level splitting Δ{it("E")} / {it("ω")}</text></g>')
o.append('<g text-anchor="end">')
for q in (-1, 0, 1):
    o.append(f'<text x="{LX0 - 7}" y="{LY - LS * q + 4}">{str(q).replace("-", "−")}</text>')
o.append("</g>")
for k in range(-5, 1):
    y = ly(10.0 ** k) + 4
    if k == 0:
        o.append(f'<text x="{RX0 - 15}" y="{y:.1f}">1</text>')
    else:
        o.append(f'<text x="{RX0 - 34}" y="{y:.1f}">10</text><text x="{RX0 - 18}" y="{y - 5:.1f}" font-size="9">−{-k}</text>')
o.append(f'<path d="M520 52h22" stroke="{RED}" stroke-width="2"/><text x="549" y="56">instantons</text>')
o.append(f'<circle cx="531" cy="74" r="4" fill="white" stroke="{BLUE}" stroke-width="2"/><text x="549" y="78">diagonalization</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
