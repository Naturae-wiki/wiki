"""Gauge fixing in a two-variable integral, and the divergent part of the gluon self-energy.

Left: circles are the orbits of the rotations of the plane, which play the part of gauge
transformations. Two gauge conditions, y = 0 and y = x^2/2, cross every circle in two points.
Right: coefficients of k^2 g_mu_nu and of -k_mu k_nu in the logarithmically divergent part of the
one-loop gluon self-energy in Feynman gauge, in units of g^2 N/16 pi^2, from the gluon loop, the
ghost loop and their sum. Only the sum has two equal coefficients, that is, is transverse.
Used by content/quantum-field-theory/non-abelian-gauge-theories/faddeev-popov-ghosts.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-field-theory/non-abelian-gauge-theories/gauge-orbits-and-ghost-loop.py
"""
from fractions import Fraction as Fr
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 320
CX, CY, U = 155, 165, 50          # centre and unit length of the left panel
LOOPS = [("gluon loop", Fr(19, 12), Fr(22, 12)), ("ghost loop", Fr(1, 12), Fr(-2, 12))]
LOOPS.append(("sum", LOOPS[0][1] + LOOPS[1][1], LOOPS[0][2] + LOOPS[1][2]))
assert LOOPS[2][1] == LOOPS[2][2] == Fr(5, 3)

o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
for r in (0.6, 1.2, 1.8, 2.4):
    o.append(f'<circle cx="{CX}" cy="{CY}" r="{r * U:.0f}" fill="none" stroke="{INK}" stroke-width="1"/>')
o.append(f'<path d="M{CX - 140} {CY}H{CX + 140}" stroke="{BLUE}" stroke-width="2.5"/>')
pts = " ".join(f"{CX + x / 20 * U:.1f},{CY - (x / 20) ** 2 / 2 * U:.1f}" for x in range(-46, 47, 2))
o.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2.5" stroke-dasharray="7 4"/>')
for r in (0.6, 1.2, 1.8, 2.4):
    y = sqrt(1 + r * r) - 1       # x^2 = 2y and x^2 + y^2 = r^2
    x = sqrt(2 * y)
    for s in (-1, 1):
        o.append(f'<circle cx="{CX + s * r * U:.1f}" cy="{CY}" r="4" fill="{BLUE}"/>')
        o.append(f'<rect x="{CX + s * x * U - 4:.1f}" y="{CY - y * U - 4:.1f}" width="8" height="8" fill="{RED}"/>')
o.append(f'<text x="{CX}" y="20" text-anchor="middle">circles: configurations related by a rotation</text>')
o.append(f'<text x="{CX + 138}" y="{CY + 20}" text-anchor="middle" fill="{BLUE}">y = 0</text>')
o.append(f'<text x="{CX + 76}" y="{CY - 122}" text-anchor="middle" fill="{RED}">y = x²/2</text>')
o.append(f'<text x="{CX}" y="308" text-anchor="middle">each condition meets each circle twice</text>')

X0, X1, Y0 = 365, 665, 250


def py(v):
    return Y0 - float(v) * 95


o.append(f'<path d="M{X0} {py(2):.0f}V{py(-.3):.0f}M{X0} {Y0}H{X1}' +
         "".join(f"M{X0} {py(v):.1f}h-4" for v in (0, .5, 1, 1.5, 2)) + f'" stroke="{INK}" fill="none"/>')
for v in (0, .5, 1, 1.5, 2):
    o.append(f'<text x="{X0 - 8}" y="{py(v) + 4:.1f}" text-anchor="end">{v:g}</text>')
for i, (name, a, b) in enumerate(LOOPS):
    x = X0 + 18 + 100 * i
    for v, dx, fill, stroke in ((a, 0, BLUE, BLUE), (b, 34, "white", RED)):
        top, h = min(py(v), Y0), abs(py(v) - Y0)
        o.append(f'<rect x="{x + dx}" y="{top:.1f}" width="28" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
        ty = py(v) - 6 if v > 0 else py(v) + 14
        label = f"{float(v):.2f}".replace("-", "−")
        o.append(f'<text x="{x + dx + 14}" y="{ty:.1f}" font-size="11" text-anchor="middle">{label}</text>')
    o.append(f'<text x="{x + 31}" y="292" text-anchor="middle">{name}</text>')
o.append(f'<rect x="{X0 + 10}" y="8" width="12" height="12" fill="{BLUE}"/><text x="{X0 + 27}" y="19">coefficient of k²g</text>')
o.append(f'<rect x="{X0 + 161}" y="9" width="11" height="11" fill="white" stroke="{RED}" stroke-width="2"/><text x="{X0 + 178}" y="19">coefficient of −kk</text>')
o.append(f'<text transform="translate(326 {py(1):.0f}) rotate(-90)" text-anchor="middle">units of g²N/16π²</text>')
o.append(f'<text x="{(X0 + X1) / 2:.0f}" y="312" text-anchor="middle">equal bars: transverse self-energy</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
