"""Left: energy levels of a transmon, from the numerical spectrum of 4 E_C n^2 - E_J cos(phi) with
E_J/h = 12 GHz and E_C/h = 0.2 GHz, against the equally spaced levels of a plain LC circuit.
Right: time of a two-qubit gate and coherence time for three platforms, on a logarithmic scale.
Sources of the times: arXiv:2408.13687 (superconducting: gate 42 ns, T2 89 us), arXiv:2511.05465
(ions: gate about 70 us) and arXiv:1701.04195 (one ion, more than 600 s), arXiv:2304.05420 (atoms:
Rabi period 1/(4.6 MHz)) and arXiv:2403.12021 (atoms: 12.6 s).
Used by content/quantum-mechanics/quantum-information-and-computation/quantum-computing-platforms.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/quantum-information-and-computation/platforms-levels-and-times.py
"""
from math import acos, cos, log10, pi, sqrt
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 700, 310
EJ, EC = 12.0, 0.2  # GHz
n = np.arange(-25, 26)
levels = np.linalg.eigvalsh(np.diag(4 * EC * n**2.0) - EJ / 2 * (np.eye(51, k=1) + np.eye(51, k=-1)))
levels = levels[:4] + EJ                   # energies above the bottom of the well
plasma = sqrt(8 * EJ * EC)

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" {extra}>{s}</text>')


# --- Left: wells and levels ---
YB, YT, EMAX = 256, 34, 17.0


def ey(e):
    return YB - e / EMAX * (YB - YT)


def px(phi):
    return 150 + phi / 2.6 * 92


out.append(f'<path d="M50 {YT}V{YB}H246' + "".join(f"M50 {ey(e):.1f}h-4" for e in (0, 5, 10, 15))
           + f'" fill="none" stroke="{INK}"/>')
for e in (0, 5, 10, 15):
    text(42, ey(e) + 4, e, 'text-anchor="end"')
text(0, 0, "energy / h, in GHz", f'transform="translate(16 {(YB + YT) / 2:.0f}) rotate(-90)" text-anchor="middle"')
text(150, YB + 18, "phase φ across the junction", 'text-anchor="middle"')
grid = [i / 20 * 2.6 for i in range(-20, 21)]
out.append('<polyline points="' + " ".join(f"{px(f):.1f},{ey(EJ * (1 - cos(f))):.1f}" for f in grid
                                           if EJ * (1 - cos(f)) < EMAX)
           + f'" fill="none" stroke="{BLUE}" stroke-width="2"/>')
out.append('<polyline points="' + " ".join(f"{px(f):.1f},{ey(EJ * f * f / 2):.1f}" for f in grid
                                           if EJ * f * f / 2 < EMAX)
           + f'" fill="none" stroke="{INK}" stroke-dasharray="3 4"/>')
for k, e in enumerate(levels):
    w = acos(1 - e / EJ) if e < 2 * EJ else 2.6
    out.append(f'<path d="M{px(-w):.1f} {ey(e):.1f}H{px(w):.1f}" stroke="{BLUE}" stroke-width="2"/>')
    text(px(0), ey(e) - 4, f"|{k}&gt;", f'text-anchor="middle" fill="{BLUE}"')
    eh = plasma * (k + 0.5)
    out.append(f'<path d="M256 {ey(eh):.1f}h34" stroke="{INK}" stroke-dasharray="3 4"/>')
    out.append(f'<path d="M300 {ey(e):.1f}h34" stroke="{BLUE}" stroke-width="2"/>')
    if k:
        gap = e - levels[k - 1]
        text(338, ey(e - gap / 2) + 4, f"{gap:.2f}", f'fill="{BLUE}" font-size="11"')
text(273, YB + 18, "LC", 'text-anchor="middle"')
text(322, YB + 18, "transmon", 'text-anchor="middle"')
text(200, 18, "transmon levels", 'text-anchor="middle" font-weight="bold"')

# --- Right: times ---
X0, X1 = 396, 684


def tx(t):
    return X0 + (log10(t) + 8) / 11.5 * (X1 - X0)


ticks = "".join(f"M{tx(10.0 ** k):.1f} {YB}v4" for k in range(-8, 4))
out.append(f'<path d="M{X0} {YB}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
for t, s in ((1e-6, "1 µs"), (1e-3, "1 ms"), (1.0, "1 s"), (1e3, "1000 s")):
    text(tx(t), YB + 18, s, 'text-anchor="middle"')
text((X0 + X1) / 2, 18, "gate time ● and coherence time ■", 'text-anchor="middle" font-weight="bold"')
ROWS = [("superconducting circuit, 2024", BLUE, 42e-9, 89e-6, "42 ns", "89 µs"),
        ("trapped ions, 2025 and 2017", RED, 70e-6, 600.0, "70 µs", "&gt; 600 s"),
        ("neutral atoms, 2023 and 2024", GREEN, 1 / 4.6e6, 12.6, "≈ 0.2 µs", "12.6 s")]
for i, (name, color, a, b, sa, sb) in enumerate(ROWS):
    y = 78 + 68 * i
    text(X0, y - 24, name, f'fill="{color}"')
    out.append(f'<path d="M{tx(a):.1f} {y}H{tx(b):.1f}" stroke="{color}" stroke-width="2"/>'
               f'<circle cx="{tx(a):.1f}" cy="{y}" r="5" fill="{color}"/>'
               f'<rect x="{tx(b) - 5:.1f}" y="{y - 5}" width="10" height="10" fill="{color}"/>')
    text(tx(a), y + 19, sa, 'text-anchor="middle" font-size="11"')
    text(tx(b), y + 19, sb, 'text-anchor="middle" font-size="11"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
