"""Rotational bands of hafnium-177, and deformation parameter against neutron number.

Left: measured levels (keV) of the two bands of Hf-177 built on K = 7/2 (negative parity) and K = 9/2
(positive parity), from the evaluated file ENSDF, with the energies A[I(I+1) - K^2 - K] fixed by the
first spacing of each band (dashed). Right: beta = (4 pi / 3 Z R^2) sqrt(B(E2)/e^2), R = 1.2 A^(1/3) fm,
from the adopted B(E2; 0+ to 2+) in e^2 b^2 of Pritychenko et al., arXiv 1312.5975, table 3.
Used by content/nuclear-physics/nuclear-models/deformed-nuclei.md.

Writes a small hand-built SVG next to this script.
Run: python figures/nuclear-physics/nuclear-models/hafnium-bands-and-deformation.py
"""
from math import pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, Y0, Y1 = 720, 380, 325, 40
BANDS = [(90, 7, "−", RED, [0, 112.95, 249.67, 409.41, 591.32, 794.44]),
         (225, 9, "+", BLUE, [321.32, 426.68, 555.18, 708.46, 882.86])]   # x, 2K, parity, colour, levels
CHAINS = [("Sm", 62, GREEN, "circle", {144: 0.259, 148: 0.713, 150: 1.347, 152: 3.461, 154: 4.345}),
          ("Er", 68, RED, "square", {156: 1.645, 158: 3.41, 160: 4.34, 162: 5.04, 164: 5.50, 166: 5.748,
                                     168: 5.723, 170: 5.838}),
          ("W", 74, BLUE, "triangle", {168: 3.22, 170: 3.50, 172: 5.363, 174: 4.38, 176: 4.953, 178: 4.552,
                                       180: 4.15, 182: 4.123, 184: 3.706, 186: 3.500}),
          ("Pb", 82, INK, "diamond", {204: 0.1587, 206: 0.0989, 208: 0.287})]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="middle", colour=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{colour}"{extra}>{s}</text>')


ey = lambda e: Y0 - e / 930 * (Y0 - Y1)
text(165, 18, "hafnium-177, energies in keV", extra=' font-weight="bold"')
for x, k2, parity, colour, levels in BANDS:
    a = (levels[1] - levels[0]) / (k2 / 2 + 1) / 2
    for n, e in enumerate(levels):
        spin, k = k2 / 2 + n, k2 / 2
        model = levels[0] + a * (spin * (spin + 1) - k * (k + 1))
        out.append(f'<path d="M{x - 30} {ey(e):.1f}h60" stroke="{colour}" stroke-width="2"/>')
        out.append(f'<path d="M{x - 30} {ey(model):.1f}h60" stroke="{INK}" stroke-dasharray="4 3"/>')
        text(x - 35, ey(e) + 4, f"{k2 + 2 * n}/2 {parity}", "end", colour)
        text(x + 35, ey(e) + 4, f"{e:.0f}", "start", colour)
    text(x, Y0 + 24, f"K = {k2}/2", colour=colour)
out.append(f'<path d="M40 {Y0 + 41}h26" stroke="{INK}" stroke-width="2"/>')
text(72, Y0 + 45, "measured", "start")
out.append(f'<path d="M150 {Y0 + 41}h26" stroke="{INK}" stroke-dasharray="4 3"/>')
text(182, Y0 + 45, "rotor formula", "start")

XA, XB = 370, 700
nx = lambda n: XA + (n - 80) / 48 * (XB - XA)
by = lambda b: Y0 - b / 0.4 * (Y0 - Y1)
text((XA + XB) / 2, 18, "deformation of even-even nuclei", extra=' font-weight="bold"')
out.append(f'<path d="M{XA} {Y1}V{Y0}H{XB}' + "".join(f"M{nx(n):.1f} {Y0}v4" for n in range(80, 129, 8))
           + "".join(f"M{XA} {by(b / 10):.1f}h-4" for b in range(5)) + f'" fill="none" stroke="{INK}"/>')
for n in range(80, 129, 8):
    text(nx(n), Y0 + 18, str(n))
for b in range(5):
    text(XA - 8, by(b / 10) + 4, f"0.{b}", "end")
text((XA + XB) / 2, Y0 + 40, "neutron number N")
text(0, 0, "deformation parameter β", extra=f' transform="translate(334 {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
for n in (82, 126):
    out.append(f'<path d="M{nx(n):.1f} {Y0}V{Y1}" stroke="{INK}" stroke-dasharray="2 4"/>')
text(nx(82) + 7, by(0.02), "N = 82, closed", "start")
text(nx(126) - 7, by(0.38), "N = 126, closed", "end")
for name, z, colour, kind, data in CHAINS:
    pts = []
    for mass, b in data.items():
        r2 = 0.0144 * mass ** (2 / 3)
        pts.append((nx(mass - z), by(4 * pi / (3 * z * r2) * sqrt(b))))
    out.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{colour}"/>')
    for x, y in pts:
        if kind == "circle":
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{colour}"/>')
        elif kind == "square":
            out.append(f'<rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" fill="white" stroke="{colour}" stroke-width="2"/>')
        else:
            d = ((0, -6), (5.5, 4), (-5.5, 4)) if kind == "triangle" else ((0, -6), (5, 0), (0, 6), (-5, 0))
            out.append(f'<polygon points="{" ".join(f"{x + u:.1f},{y + v:.1f}" for u, v in d)}" fill="{colour}"/>')
text(nx(85.2), by(0.225), "Sm", "end", GREEN)
text(nx(97), by(0.365), "Er", colour=RED)
text(nx(113.5), by(0.243), "W", "start", BLUE)
text(nx(122), by(0.065), "Pb")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
