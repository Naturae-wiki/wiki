"""Hydrogen: energy levels sorted by orbital quantum number, and radial probability densities.

Left: E_n = -13.598 eV / n^2 (reduced mass included) for n = 1 to 4, one bar for each allowed l,
with the number 2l+1 of values of m under each column. Right: P(r) = r^2 R(r)^2 for 1s, 2s and 2p, in units of 1/a, with a the
Bohr radius; triangles mark the mean radii 1.5 a, 6 a and 5 a.
Used by content/quantum-mechanics/three-dimensional-problems/hydrogen-atom.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/three-dimensional-problems/hydrogen-levels-and-radial-densities.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 320
Y0, Y1 = 262, 34
E1 = 13.598
R_MAX, P_MAX = 14.0, 0.6

DENS = [  # label, colour, dashes, P(r) with r in units of a, mean radius
    ("1s", RED, "", lambda r: 4 * r * r * exp(-2 * r), 1.5),
    ("2s", BLUE, "7 4", lambda r: r * r * (2 - r) ** 2 * exp(-r) / 8, 6.0),
    ("2p", GREEN, "2 4", lambda r: r ** 4 * exp(-r) / 24, 5.0),
]


def ey(e):
    """Energy in eV -> pixel row (0 eV near the top)."""
    return 48 - e / 14 * (Y0 - 48)


def lx(l):
    return 72 + 62 * l


def rx(r):
    return 392 + r / R_MAX * 250


def py(p):
    return Y0 - p / P_MAX * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">']
out.append(f'<path d="M58 {Y1}V{Y0}' + "".join(f"M58 {ey(-e):.1f}h-4" for e in range(0, 15, 2)) + '"/>')
out.append(f'<path d="M58 {ey(0):.1f}H318" stroke-dasharray="5 3"/>')
bars = "".join(f"M{lx(l)} {ey(-E1 / n ** 2):.1f}h44" for n in range(1, 5) for l in range(n))
out.append(f'<path d="{bars}" stroke-width="2"/>')
out.append(f'<path d="M{rx(0)} {Y1}V{Y0}H{rx(R_MAX)}'
           + "".join(f"M{rx(t):.1f} {Y0}v4" for t in range(0, 15, 2))
           + "".join(f"M{rx(0)} {py(t / 10):.1f}h-4" for t in range(7)) + '"/>')
for _, c, d, f, _ in DENS:
    pts = " ".join(f"{rx(r):.1f},{py(f(r)):.1f}" for r in (i * 0.14 for i in range(101)))
    dash = f' stroke-dasharray="{d}"' if d else ""
    out.append(f'<polyline points="{pts}" stroke="{c}" stroke-width="2"{dash}/>')
out.append("</g>")
for _, c, _, _, m in DENS:
    x = rx(m)
    out.append(f'<polygon points="{x:.1f},{Y0 - 1} {x - 4:.1f},{Y0 - 9} {x + 4:.1f},{Y0 - 9}" fill="{c}"/>')
for x, y, i in ((432, 66, 0), (524, 176, 1), (462, 146, 2)):
    out.append(f'<text x="{x}" y="{y}" fill="{DENS[i][1]}">{DENS[i][0]}</text>')
out.append('<g text-anchor="middle">')
for l, s in enumerate("spdf"):
    out.append(f'<text x="{lx(l) + 22}" y="{Y0 + 18}">ℓ = {l} ({s})</text>'
               f'<text x="{lx(l) + 22}" y="{Y0 + 36}">{2 * l + 1} state{"s" * (l > 0)}</text>')
out.append('<text x="188" y="16">energy levels</text>')
out.append(f'<text x="{rx(7):.1f}" y="16">radial probability densities</text>')
for t in range(0, 15, 2):
    out.append(f'<text x="{rx(t):.1f}" y="{Y0 + 18}">{t}</text>')
out.append(f'<text x="{rx(7):.1f}" y="{Y0 + 40}">distance from the nucleus r / a</text>')
out.append(f'<text transform="translate(16 {(Y0 + Y1) / 2:.0f}) rotate(-90)">energy (eV)</text>')
out.append(f'<text transform="translate(352 {(Y0 + Y1) / 2:.0f}) rotate(-90)">P(r) '
           f'in units of 1/a</text></g>')
for n in range(1, 4):
    out.append(f'<text x="{lx(n - 1) + 52}" y="{ey(-E1 / n ** 2) + 4 + (n == 3) * 3:.1f}">n = {n}</text>')
out.append(f'<text x="70" y="{ey(0) - 5:.1f}">ionization, E = 0</text>')
out.append(f'<text x="{lx(3) + 48}" y="{ey(-E1 / 16) + 4:.1f}">n = 4</text>')
out.append('<g text-anchor="end">')
for e in range(0, 15, 2):
    out.append(f'<text x="51" y="{ey(-e) + 4:.1f}">{"−" if e else ""}{e}</text>')
for t in range(7):
    out.append(f'<text x="{rx(0) - 7}" y="{py(t / 10) + 4:.1f}">{t / 10:.1f}</text>')
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
