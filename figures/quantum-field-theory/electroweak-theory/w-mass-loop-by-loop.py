"""Electroweak renormalization: the top-bottom loops, and the predicted W mass step by step.

Left: loops that shift the masses of W and W3 by different amounts. Right: M_W from alpha, G_F and
M_Z at lowest order, with the running charge (Delta alpha = 0.0591), with Delta rho for m_t = 172.5 GeV,
and the complete prediction and measurement (arXiv:2607.09861).
Used by content/quantum-field-theory/electroweak-theory/electroweak-renormalization.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/electroweak-theory/w-mass-loop-by-loop.py
"""
from math import pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 700, 290
ALPHA, GF, MZ, MT = 1 / 137.036, 1.16638e-5, 91.1879, 172.5


def m_w(d_alpha, rho):
    """Solve M_W^2 s^2 = pi alpha / (sqrt2 G_F) with M_W^2 = rho c^2 M_Z^2."""
    a = pi * ALPHA / (1 - d_alpha) / (sqrt(2) * GF) / (rho * MZ ** 2)
    s2 = (1 - sqrt(1 - 4 * a)) / 2
    return sqrt(rho * (1 - s2)) * MZ


d_rho = 3 * GF * MT ** 2 / (8 * sqrt(2) * pi ** 2)
STEPS = [("lowest order", m_w(0, 1), INK, "circle"), ("+ running charge", m_w(0.0591, 1), BLUE, "square"),
         ("+ top and bottom", m_w(0.0591, 1 + d_rho), GREEN, "triangle"), ("all known corrections", 80.3558, RED, "diamond")]
MEAS, ERR = 80.3625, 0.0077
print("Delta rho %.5f" % d_rho, [round(m, 3) for _, m, *_ in STEPS])


def x(m):
    return 455 + (m - 79.8) / 1.3 * 225


def wave(x0, y0, n):
    """Wavy boson line of n periods of 12 px."""
    return f"M{x0} {y0}" + "q3 -7 6 0t6 0" * n


def loop(cx, cy, top, bottom, name):
    r = 27
    s = f'<path d="{wave(cx - r - 36, cy, 3)}{wave(cx + r, cy, 3)}" fill="none" stroke="{BLUE}" stroke-width="1.8"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    s += f'<path d="M{cx - 4} {cy - r - 5}l8 5l-8 5zM{cx + 4} {cy + r - 5}l-8 5l8 5z" fill="{INK}"/>'
    s += f'<circle cx="{cx - r}" cy="{cy}" r="3.5" fill="{INK}"/><circle cx="{cx + r}" cy="{cy}" r="3.5" fill="{INK}"/>'
    s += f'<text x="{cx}" y="{cy - r - 9}">{top}</text><text x="{cx}" y="{cy + r + 19}">{bottom}</text>'
    return s + f'<text x="{cx - r - 20}" y="{cy - 12}">{name}</text><text x="{cx + r + 20}" y="{cy - 12}">{name}</text>'


def marker(kind, a, b, c):
    if kind == "circle":
        return f'<circle cx="{a:.1f}" cy="{b}" r="5.5" fill="{c}"/>'
    if kind == "square":
        return f'<rect x="{a - 5:.1f}" y="{b - 5}" width="10" height="10" fill="{c}"/>'
    if kind == "triangle":
        return f'<path d="M{a:.1f} {b - 7}l6 11h-12z" fill="{c}"/>'
    return f'<path d="M{a:.1f} {b - 7}l6 7l-6 7l-6 -7z" fill="{c}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">']
out += [loop(150, 62, "t", "b", "W"), loop(72, 200, "t", "t", "W³"), loop(228, 200, "b", "b", "W³")]
out.append('<text x="150" y="134">unequal masses in one loop</text><text x="154" y="272">equal masses in each loop</text>')

ticks = "".join(f"M{x(79.8 + 0.2 * k):.1f} 235v4" for k in range(7))
out.append(f'<rect x="{x(MEAS - ERR):.1f}" y="30" width="{x(MEAS + ERR) - x(MEAS - ERR):.1f}" height="205" fill="{RED}" fill-opacity=".3"/>')
out.append(f'<path d="M455 235H680{ticks}" fill="none" stroke="{INK}"/>')
out.append(f'<text x="{x(MEAS):.1f}" y="22">measured</text>')
prev = None
for i, (name, m, color, kind) in enumerate(STEPS):
    yy = 62 + 46 * i
    if prev:
        out.append(f'<path d="M{x(prev):.1f} {yy - 46}V{yy}H{x(m):.1f}" fill="none" stroke="{INK}" stroke-width=".9" stroke-dasharray="3 3"/>')
    out.append(marker(kind, x(m), yy, color))
    out.append(f'<text x="446" y="{yy + 4}" text-anchor="end">{name}</text>')
    lab = f"{m:.3f}" if i == 3 else f"{m:.2f}"
    side = (x(m) - 10, "end") if i in (0,) else (x(m) + 10, "start") if i == 2 else (x(m), "middle")
    out.append(f'<text x="{side[0]:.1f}" y="{yy + {1: -11, 3: 22}.get(i, 4)}" text-anchor="{side[1]}" fill="{color}">{lab}</text>')
    prev = m
out += [f'<text x="{x(79.8 + 0.2 * k):.1f}" y="252">{79.8 + 0.2 * k:.1f}</text>' for k in range(7)]
out.append('<text x="567" y="276">predicted W mass (GeV)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
