"""Ground state of a box whose right wall jumps from L to 2L.

Left: the old ground state, unchanged just after the jump, with the three lowest states of the new
box. Right: probabilities P_n = |<n'|psi>|^2 of the new levels against their energy E'_n = n^2 E_1/4,
where E_1 is the old ground-state energy; the triangle marks the mean energy, which stays at E_1.
Used by content/quantum-mechanics/approximation-methods/sudden-approximation.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/approximation-methods/sudden-box-expansion.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 740, 340
XL, WL, XR, WR = 30, 300, 420, 290


def text(x, y, s, colour=INK, anchor="middle", size=12):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def line(xs, ys, colour, dash="", width=2):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{colour}" stroke-width="{width}"{d}/>'


def probability(n):
    """|<n'|psi>|^2 by the closed form."""
    if n == 2:
        return 0.5
    return 32 / np.pi**2 / (n * n - 4) ** 2 if n % 2 else 0.0


# Check the closed form by numerical integration.
u = (np.arange(200000) + 0.5) / 200000
for n in range(1, 8):
    overlap = np.mean(np.sqrt(2) * np.sin(np.pi * u) * np.sin(n * np.pi * u / 2))
    assert abs(overlap**2 - probability(n)) < 1e-6

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="DejaVu Sans, Verdana, sans-serif">']

# --- Left: four rows with a common x axis ---
x = np.linspace(0, 2, 61)
rows = [(85, RED, "", "state just after the jump", np.where(x < 1, np.sqrt(2) * np.sin(np.pi * x), 0))]
for k, (y, colour, dash) in enumerate([(155, BLUE, "7 4"), (218, GREEN, "2 3"), (281, INK, "9 3 2 3")], 1):
    rows.append((y, colour, dash, f"n = {k}", np.sin(k * np.pi * x / 2)))
for y, colour, dash, label, f in rows:
    out.append(f'<path d="M{XL} {y}h{WL}" stroke="{INK}" stroke-width="0.7"/>')
    out.append(line(XL + x / 2 * WL, y - 22 * f, colour, dash, 2.2))
out.append(f'<path d="M{XL} 40V305M{XL + WL} 40V305" stroke="{INK}" stroke-width="3"/>')
out.append(f'<path d="M{XL + WL / 2} 40V305" stroke="{INK}" stroke-dasharray="3 4"/>')
out.append(text(XL + 0.75 * WL, 78, "old ground state", RED))
for k, (y, colour) in enumerate(((155, BLUE), (218, GREEN), (281, INK)), 1):
    out.append(text(XL + WL + 8, y + 4, f"n = {k}", colour, "start"))
out.append(text(XL, 324, "0") + text(XL + WL / 2, 324, "L (old wall)") + text(XL + WL, 324, "2L (new wall)"))
out.append(text(XL + WL / 2, 22, "wave functions", size=13))

# --- Right: energy distribution, x axis E'/E_1 = n^2/4 up to 7 ---
Y0, Y1 = 270, 50


def rx(v):
    return XR + v / 7 * WR


def ry(p):
    return Y0 - p / 0.6 * (Y0 - Y1)


out.append(f'<path d="M{XR} {Y1 - 8}V{Y0}H{XR + WR}' + "".join(f"M{rx(v):.1f} {Y0}v5" for v in range(8))
           + "".join(f"M{XR} {ry(p):.1f}h-5" for p in (0, 0.25, 0.5)) + f'" fill="none" stroke="{INK}"/>')
for v in range(8):
    out.append(text(rx(v), Y0 + (30 if v == 1 else 19), v))
for p in (0, 0.25, 0.5):
    out.append(text(XR - 9, ry(p) + 4, p, anchor="end"))
for n in range(1, 6):
    p, v = probability(n), n * n / 4
    colour = {1: BLUE, 2: GREEN}.get(n, INK)
    if p:
        out.append(f'<path d="M{rx(v):.1f} {Y0}V{ry(p):.1f}" stroke="{colour}" stroke-width="9"/>')
    xt = rx(v) + (9 if n == 1 else 0)       # keep the first label off the axis
    out.append(text(xt, ry(p) - 21, f"n = {n}", colour) + text(xt, ry(p) - 7, f"{p:.3f}" if p else "0", colour))
out.append(f'<path d="M{rx(1):.1f} {Y0 + 3}l-6 12h12z" fill="{RED}"/>')
out.append(text(XR + WR / 2, Y0 + 54, "new energy E' in units of the old E₁ (triangle: mean)"))
out.append(text(XR + WR / 2, 22, "probability of each new level", size=13))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
