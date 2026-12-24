"""Landau levels of a conduction electron in gallium arsenide (mass 0.067 m_e) at 10 T.

Left: in the Landau gauge each value of k gives a parabola centred on a different x_k; three of
them, two magnetic lengths apart, with the levels n = 0, 1, 2 and the n = 0 density on each.
Right: the uniform band of states of the free motion in two dimensions, cut into slices of width
hbar omega_c; the field gathers each slice into one level at its middle.
Used by content/quantum-mechanics/three-dimensional-problems/landau-levels.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/three-dimensional-problems/landau-level-states.py
"""
from math import exp, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 320
Y0, Y1 = 262, 34
HBAR, QE, ME = 1.054571817e-34, 1.602176634e-19, 9.1093837139e-31
B, M = 10.0, 0.067 * ME
HW = HBAR * B / M * 1e3                       # hbar omega_c in meV (the charge cancels in eV)
LB = sqrt(HBAR / (QE * B)) * 1e9              # magnetic length in nm
PER_LEVEL = QE * B / (2 * 3.141592653589793 * HBAR)   # states per m^2, one spin direction
E_MAX = 3 * HW
WELLS = [(-2, RED, ""), (0, BLUE, "7 4"), (2, GREEN, "2 4")]   # centre / LB, colour, dashes


def x(s):
    """Position in units of the magnetic length -> pixel column."""
    return 190 + 33 * s


def ey(e):
    return Y0 - e / E_MAX * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">']
out.append(f'<path d="M52 {Y1}V{Y0}H328' + "".join(f"M52 {ey(e):.1f}h-4" for e in range(0, 51, 10))
           + "".join(f"M{x(s / LB):.1f} {Y0}v4" for s in range(-30, 31, 10)) + '"/>')
for n in range(3):
    out.append(f'<path d="M52 {ey(HW * (n + 0.5)):.1f}H328" stroke-width="0.7"/>')
for c, color, dash in WELLS:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    top = sqrt(6)      # the parabola reaches 3 hbar omega_c at this distance, in units of LB
    pts = [(c + top * i / 24, HW * (top * i / 24) ** 2 / 2) for i in range(-24, 25)]
    pts = [(p, e) for p, e in pts if 52 <= x(p) <= 328]
    out.append('<polyline points="' + " ".join(f"{x(p):.1f},{ey(e):.1f}" for p, e in pts)
               + f'" stroke="{color}" stroke-width="2"{d}/>')
    base = ey(HW / 2)
    dens = " ".join(f"{x(c + t / 8):.1f},{base - 26 * exp(-(t / 8) ** 2):.1f}" for t in range(-18, 19))
    out.append(f'<polygon points="{dens}" fill="{color}" fill-opacity="0.25" stroke="{color}"/>')
# Right: slices of the band and the levels
for i in range(3):
    top, h = ey(HW * (i + 1)), ey(0) - ey(HW)
    out.append(f'<rect x="400" y="{top:.1f}" width="76" height="{h:.1f}" fill="{INK}" '
               f'fill-opacity="{0.10 if i % 2 else 0.2}"/>')
    m = ey(HW * (i + 0.5))
    out.append(f'<path d="M480 {top + 3:.1f}L532 {m:.1f}L480 {top + h - 3:.1f}" stroke-dasharray="3 3"/>')
    out.append(f'<path d="M536 {m:.1f}h76" stroke="{BLUE}" stroke-width="4"/>')
out.append("</g>")
out.append('<g text-anchor="middle">')
for s in range(-30, 31, 10):
    out.append(f'<text x="{x(s / LB):.1f}" y="{Y0 + 18}">{str(s).replace("-", "−")}</text>')
out.append(f'<text x="190" y="{Y0 + 40}">x (nm)</text>')
out.append('<text x="190" y="16">states with three values of the wavenumber</text>')
out.append('<text x="510" y="16">free band gathered into levels</text>')
out.append(f'<text x="438" y="{Y0 + 18}">B = 0</text><text x="574" y="{Y0 + 18}">B = 10 T</text>')
out.append(f'<text x="510" y="{Y0 + 40}">each slice and each level: {PER_LEVEL / 1e15:.2f} × 10¹⁵ states/m²</text>')
for i in range(3):
    out.append(f'<text x="438" y="{ey(HW * (i + 0.5)) + 4:.1f}">{HW:.1f} meV</text>')
    out.append(f'<text x="574" y="{ey(HW * (i + 0.5)) - 7:.1f}">n = {i}: {HW * (i + 0.5):.1f}</text>')
out.append(f'<text transform="translate(14 {(Y0 + Y1) / 2:.0f}) rotate(-90)">energy (meV)</text></g>')
out.append('<g text-anchor="end">')
for e in range(0, 51, 10):
    out.append(f'<text x="45" y="{ey(e) + 4:.1f}">{e}</text>')
out.append("</g>")
for n in range(3):
    out.append(f'<text x="332" y="{ey(HW * (n + 0.5)) + 4:.1f}">n = {n}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
