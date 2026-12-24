"""Energy bands of an electron in a row of rectangular barriers (Kronig-Penney model).

Barriers 2 eV high and 0.2 nm wide, wells 0.8 nm wide, period d = 1 nm.
Left: D(E), the function whose value must equal cos(qd); energies with |D| > 1 are gaps (shaded).
Right: the bands E(q) in the reduced zone, with the free-electron parabola folded back for comparison.
Used by content/quantum-mechanics/one-dimensional-problems/periodic-potentials.md.

Run: python figures/quantum-mechanics/one-dimensional-problems/kronig-penney-bands.py
"""

from cmath import cos, sin, sqrt
from math import acos, pi
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 350
C = 0.0380998                # hbar^2 / (2 m_e) in eV nm^2
V0, B, WELL = 2.0, 0.2, 0.8  # eV, nm, nm
E_MAX = 4.6
Y0, Y1 = 290, 34
LX0, LX1, RX0, RX1 = 52, 300, 372, 600


def disc(e):
    """D(E) = cosh(kappa b) cos(k w) + (kappa^2 - k^2) / (2 k kappa) sinh(kappa b) sin(k w)."""
    k, q = sqrt(e / C), sqrt(complex(e - V0) / C)      # kappa = i q
    return (cos(q * B) * cos(k * WELL) - (q * q + k * k) / (2 * k * q) * sin(q * B) * sin(k * WELL)).real


def poly(points, style):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="none" {style}/>'


def text(x, y, s, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" {extra}>{s}</text>'


def ey(e):
    return Y0 - e / E_MAX * (Y0 - Y1)


def dx(v):
    return LX0 + (v + 2.5) / 5 * (LX1 - LX0)


def qx(u):
    """u = q d / pi"""
    return RX0 + (u + 1) / 2 * (RX1 - RX0)


MID = 'text-anchor="middle"'
grid = [0.0005 + 0.001 * j for j in range(int(E_MAX * 1000))]
bands, inside = [], False
for e in grid:
    ok = abs(disc(e)) <= 1
    if ok and not inside:
        bands.append([])
    if ok:
        bands[-1].append(e)
    inside = ok

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']
edges = [0.0] + [e for b in bands for e in (b[0], b[-1])]
for lo, hi in zip(edges[::2], edges[1::2]):
    for a, b in ((LX0, LX1), (RX0, RX1)):
        out.append(f'<rect x="{a}" y="{ey(hi):.1f}" width="{b - a}" height="{ey(lo) - ey(hi):.1f}" fill="{INK}" opacity="0.12"/>')

# --- Left ---
out.append(f'<path d="M{LX0} {Y1}V{Y0}H{LX1}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{dx(-1):.1f} {Y1}V{Y0}M{dx(1):.1f} {Y1}V{Y0}" stroke="{INK}" stroke-dasharray="4 3"/>')
out.append(poly([(dx(disc(e)), ey(e)) for e in grid[::25] if disc(e) < 2.5], f'stroke="{RED}" stroke-width="2"'))
for v in (-2, -1, 0, 1, 2):
    out.append(f'<path d="M{dx(v):.1f} {Y0}v4" stroke="{INK}"/>' + text(dx(v), Y0 + 18, str(v).replace("-", "−"), MID))
for e in range(5):
    out.append(f'<path d="M{LX0} {ey(e):.1f}h-4M{RX0} {ey(e):.1f}h-4" stroke="{INK}"/>')
    out.append(text(LX0 - 7, ey(e) + 4, e, 'text-anchor="end"') + text(RX0 - 7, ey(e) + 4, e, 'text-anchor="end"'))
out.append(text((LX0 + LX1) / 2, Y0 + 40, "D(E), to be equal to cos qd", MID))
out.append(f'<text transform="translate(18 {(Y0 + Y1) / 2:.0f}) rotate(-90)" {MID}>energy E (eV)</text>')
out.append(text((dx(-1) + dx(1)) / 2, 22, "allowed: −1 to 1", MID))

# --- Right ---
out.append(f'<path d="M{RX0} {Y1}V{Y0}H{RX1}V{Y1}" fill="none" stroke="{INK}"/>')
for n in range(3):                                     # folded free parabola
    for s in (-1, 1):
        us = [j / 20 for j in range(21)]
        pts = [(s * u, C * ((n + u if n % 2 == 0 else n + 1 - u) * pi) ** 2) for u in us]
        pts = [(qx(u), ey(e)) for u, e in pts if e < E_MAX]
        out.append(poly(pts, f'stroke="{INK}" stroke-width="1" stroke-dasharray="2 3"'))
for i, band in enumerate(bands):
    pick = band[:12:2] + band[12:-12:20] + band[-12::2] + [band[-1]]
    half = [(acos(max(-1, min(1, disc(e)))) / pi, e) for e in pick]
    half[0] = (round(half[0][0]), half[0][1])          # band edges lie at q = 0 or pi/d
    if i < 3:
        half[-1] = (round(half[-1][0]), half[-1][1])
    if half[0][0] > 0.5:
        half = half[::-1]
    full = [(-u, e) for u, e in half[::-1]] + half
    if i == 3:                                         # the plot cuts the fourth band
        for part in ([(-u, e) for u, e in half], half):
            out.append(poly([(qx(u), ey(e)) for u, e in part], f'stroke="{BLUE}" stroke-width="2.4"'))
    else:
        out.append(poly([(qx(u), ey(e)) for u, e in full], f'stroke="{BLUE}" stroke-width="2.4"'))
    out.append(text(RX1 + 8, ey((band[0] + band[-1]) / 2) + 4, f"band {i + 1}"))
for u, lab in ((-1, "−π/d"), (0, "0"), (1, "π/d")):
    out.append(f'<path d="M{qx(u):.1f} {Y0}v4" stroke="{INK}"/>' + text(qx(u), Y0 + 18, lab, MID))
out.append(text((RX0 + RX1) / 2, Y0 + 40, "Bloch wavenumber q", MID))
out.append(text((RX0 + RX1) / 2, 22, "solid: bands; dotted: free electron", MID))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
