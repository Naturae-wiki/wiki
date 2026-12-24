"""Yukawa couplings of the charged fermions, and Higgs couplings measured by CMS.

Left: y = sqrt(2) m / v by generation (PDG 2026 masses). Right: kappa m / v with the CMS modifiers of
arXiv:2207.00043 (figure 4, left), against the line m / v; quark masses for b and t at the scale of the
Higgs mass (2.77 and 165 GeV).
Used by content/particle-physics/standard-model/fermion-masses.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/particle-physics/standard-model/yukawa-couplings.py
"""
from math import log10, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 700, 320
VEV = 246.22
UP = [("u", 2.16e-3), ("c", 1.273), ("t", 172.6)]
DOWN = [("d", 4.70e-3), ("s", 92.9e-3), ("b", 4.186)]
LEP = [("e", 0.51099895e-3), ("μ", 0.1056584), ("τ", 1.77693)]
CMS = [("μ", 0.1056584, 1.12, 0.21, 0.22, GREEN, "triangle"), ("τ", 1.77693, 0.92, 0.08, 0.08, GREEN, "triangle"),
       ("b", 2.768, 0.99, 0.17, 0.16, RED, "square"), ("t", 165.05, 1.01, 0.11, 0.10, BLUE, "circle")]
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def y(c):
    return 265 - (log10(c) + 6) / 6.3 * 235


def u(m):
    return 420 + (log10(m) + 1.4) / 4 * 260


def v(c):
    return 265 - (log10(c) + 4) / 4.2 * 235


def marker(kind, a, b, c):
    if kind == "circle":
        return f'<circle cx="{a:.1f}" cy="{b:.1f}" r="5" fill="{c}"/>'
    if kind == "square":
        return f'<rect x="{a - 4.5:.1f}" y="{b - 4.5:.1f}" width="9" height="9" fill="{c}"/>'
    return f'<path d="M{a:.1f} {b - 6:.1f}l5.5 10h-11z" fill="{c}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">']
ticks = "".join(f"M60 {y(10.0 ** k):.1f}h-4" for k in range(-6, 1)) + "".join(f"M420 {v(10.0 ** k):.1f}h-4" for k in range(-4, 1))
ticks += "".join(f"M{u(10.0 ** k):.1f} 265v4" for k in range(-1, 3))
out.append(f'<path d="M60 28V265H325M420 28V265H682{ticks}" fill="none" stroke="{INK}"/>')
for row, color, kind, dx in ((UP, BLUE, "circle", 0), (DOWN, RED, "square", 24), (LEP, GREEN, "triangle", 48)):
    pts = [(82 + 84 * i + dx, y(sqrt(2) * m / VEV)) for i, (_, m) in enumerate(row)]
    for (a, b), (name, m) in zip(pts, row):
        out.append(marker(kind, a, b, color))
        out.append(f'<text x="{a}" y="{b - 10:.1f}" font-size="13">{name}</text>')
        print(name, "%.3g" % (sqrt(2) * m / VEV))
for k in range(-6, 1):
    out.append(f'<text x="52" y="{y(10.0 ** k) + 4:.1f}" text-anchor="end">{"1" if k == 0 else "10" + str(k).translate(SUP)}</text>')
for k in range(-4, 1):
    out.append(f'<text x="412" y="{v(10.0 ** k) + 4:.1f}" text-anchor="end">{"1" if k == 0 else "10" + str(k).translate(SUP)}</text>')
for i, n in enumerate(("first", "second", "third")):
    out.append(f'<text x="{106 + 84 * i}" y="284">{n}</text>')
out.append('<text x="192" y="308">generation</text>')
out.append('<text transform="translate(16 146) rotate(-90)">Yukawa coupling</text>')
for i, (t, c, kind) in enumerate((("up-type quark", BLUE, "circle"), ("down-type quark", RED, "square"), ("charged lepton", GREEN, "triangle"))):
    out.append(marker(kind, 76, 40 + 18 * i, c))
    out.append(f'<text x="87" y="{44 + 18 * i}" text-anchor="start">{t}</text>')

lo, hi = 0.05, 230
out.append(f'<path d="M{u(lo):.1f} {v(lo / VEV):.1f}L{u(hi):.1f} {v(hi / VEV):.1f}" stroke="{INK}" stroke-dasharray="6 4" fill="none"/>')
for name, m, k, up, dn, color, kind in CMS:
    a = u(m)
    out.append(f'<path d="M{a:.1f} {v((k + up) * m / VEV):.1f}V{v((k - dn) * m / VEV):.1f}" stroke="{color}" stroke-width="2"/>')
    out.append(marker(kind, a, v(k * m / VEV), color))
    out.append(f'<text x="{a - 9:.1f}" y="{v(k * m / VEV) - 9:.1f}" font-size="13">{name}</text>')
for k in range(-1, 3):
    out.append(f'<text x="{u(10.0 ** k):.1f}" y="282">{10.0 ** k:g}</text>')
out.append(f'<text x="{u(14):.1f}" y="{v(0.012):.1f}" text-anchor="start">prediction m / v</text>')
out.append('<text x="550" y="308">fermion mass (GeV)</text>')
out.append('<text transform="translate(372 146) rotate(-90)">coupling to the Higgs boson</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
