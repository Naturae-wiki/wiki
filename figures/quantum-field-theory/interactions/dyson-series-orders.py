"""Time ordering in the Dyson series, and how its partial sums approach the exact evolution.

Left: the square of times (t1, t2); the time-ordered integrand has the same integral over the two
triangles, hence the factor 1/2!. Right: probability that the vacuum of the zero mode of a phi^4
field in a box, H = omega (n + 1/2) + g q^4 / 24 with omega = m and g / m^3 = 0.4, holds two
quanta after a time t: exact (matrix diagonalization) and from the series to first and second order.
Used by content/quantum-field-theory/interactions/interaction-picture-in-qft.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/interactions/dyson-series-orders.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 290
SX, SY, A = 48, 238, 180              # left: lower left corner and side of the square
X0, X1, Y0, Y1 = 340, 664, 238, 40    # right plot frame
T_MAX, P_MAX = 6.5, 2.0               # time in 1/m, probability in units of 1e-3
N, G = 60, 0.4


def series():
    """Times, and probabilities of two quanta: exact, first order, second order."""
    a = np.diag(np.sqrt(np.arange(1, N)), 1)
    q = (a + a.T) / np.sqrt(2)
    e0 = np.arange(N) + 0.5
    v = G / 24 * np.linalg.matrix_power(q, 4)
    w, u = np.linalg.eigh(np.diag(e0) + v)
    t = np.linspace(0, T_MAX, 2601)
    h = t[1] - t[0]
    exact = np.array([abs(u[2] @ (np.exp(-1j * w * s) * u[0])) ** 2 for s in t])
    ph = np.exp(1j * np.outer(t, e0))
    c = [np.zeros((len(t), N), complex)]
    c[0][:, 0] = 1
    for _ in range(2):
        f = -1j * ph * ((ph.conj() * c[-1]) @ v)
        step = np.zeros_like(f)
        step[1:] = np.cumsum((f[1:] + f[:-1]) * h / 2, axis=0)
        c.append(step)
    return t, exact, abs(c[1][:, 2]) ** 2, abs(c[1][:, 2] + c[2][:, 2]) ** 2


def px(t):
    return X0 + t / T_MAX * (X1 - X0)


def py(p):
    return Y0 - p / P_MAX * (Y0 - Y1)


t, exact, first, second = series()
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
out.append(f'<path d="M{SX} {SY}h{A}v-{A}z" fill="{BLUE}" fill-opacity="0.22"/>')
out.append(f'<path d="M{SX} {SY}v-{A}h{A}z" fill="{RED}" fill-opacity="0.10"/>')
out.append('<g fill="none">')
out.append(f'<path d="M{SX} {SY}h{A}v-{A}h-{A}z" stroke="{INK}"/>')
out.append(f'<path d="M{SX} {SY}l{A} -{A}" stroke="{INK}" stroke-dasharray="5 3"/>')
ticks = "".join(f"M{px(s):.1f} {Y0}v4" for s in range(7))
ticks += "".join(f"M{X0} {py(p):.1f}h-4" for p in (0, 0.5, 1, 1.5, 2))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" stroke="{INK}"/>')
styles = ((first, RED, ' stroke-dasharray="7 4"', "first order"),
          (second, GREEN, ' stroke-dasharray="2 3"', "to second order"),
          (exact, INK, "", "exact"))
for k, (p, color, dash, label) in enumerate(styles):
    pts = " ".join(f"{px(s):.1f},{py(1e3 * v):.1f}" for s, v in zip(t[::40], p[::40]))
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2"{dash}/>')
    x = X0 + 10 + (0, 112, 246)[k]
    out.append(f'<path d="M{x} 18h24" stroke="{color}" stroke-width="2"{dash}/>')
out.append("</g>")
for k, (_, color, _, label) in enumerate(styles):
    out.append(f'<text x="{X0 + 39 + (0, 112, 246)[k]}" y="22" fill="{color}">{label}</text>')
hi, t1, t2 = "H", "t₁", "t₂"
out.append('<g text-anchor="middle">')
out.append(f'<text x="{SX + 0.67 * A:.0f}" y="{SY - 0.27 * A:.0f}">{t1} &gt; {t2}</text>'
           f'<text x="{SX + 0.67 * A:.0f}" y="{SY - 0.27 * A + 18:.0f}">{hi}({t1}) {hi}({t2})</text>')
out.append(f'<text x="{SX + 0.33 * A:.0f}" y="{SY - 0.77 * A:.0f}">{t2} &gt; {t1}</text>'
           f'<text x="{SX + 0.33 * A:.0f}" y="{SY - 0.77 * A + 18:.0f}">{hi}({t2}) {hi}({t1})</text>')
out.append(f'<text x="{SX + A / 2:.0f}" y="{SY + 34}">{t1}</text>'
           f'<text x="{SX - 26}" y="{SY - A / 2:.0f}">{t2}</text>')
out.append(f'<text x="{SX}" y="{SY + 16}">t′</text><text x="{SX + A}" y="{SY + 16}">t</text>'
           f'<text x="{SX - 10}" y="{SY}">t′</text><text x="{SX - 10}" y="{SY - A + 6}">t</text>')
for s in range(7):
    out.append(f'<text x="{px(s):.1f}" y="{Y0 + 17}">{s}</text>')
out.append(f'<text x="{(X0 + X1) / 2:.0f}" y="{Y0 + 38}">time × m</text>')
out.append(f'<text transform="translate({X0 - 40} {(Y0 + Y1) / 2:.0f}) rotate(-90)">'
           f'probability of two quanta × 1000</text>')
out.append('</g><g text-anchor="end">')
for p in (0, 0.5, 1, 1.5, 2):
    out.append(f'<text x="{X0 - 8}" y="{py(p) + 4:.1f}">{p:.1f}</text>')
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
