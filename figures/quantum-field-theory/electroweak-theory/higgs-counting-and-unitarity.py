"""Higgs mechanism: counting of degrees of freedom, and the growth of longitudinal scattering.

Left: abelian model, two transverse polarizations and two real scalars become three polarizations
and one scalar. Right: |M| for W+W- -> ZZ with longitudinal bosons at s >> M_W^2 (equivalence
theorem): s/v^2 without a Higgs boson, (m_h^2/v^2) s/(s - m_h^2) with one of 125 GeV.
Used by content/quantum-field-theory/electroweak-theory/higgs-mechanism.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/electroweak-theory/higgs-counting-and-unitarity.py
"""
from math import log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 700, 310
VEV, MH = 246.22, 125.1  # GeV


def bare(E):
    return (E / VEV) ** 2


def full(E):
    return (MH / VEV) ** 2 * E * E / (E * E - MH * MH)


def u(E):
    return 420 + log10(E / 300) * 250


def v(m):
    return 255 - (log10(m) + 1) / 3.3 * 215


bound = sqrt(8 * pi) * VEV
print(f"bound {bound:.0f} GeV; |M| there {bare(bound):.1f} and {full(bound):.3f}; at 3 TeV {bare(3000):.0f}, {full(3000):.3f}")

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">']

# --- Left: boxes ---
LEFT = [("A, transverse 1", BLUE, ""), ("A, transverse 2", BLUE, ""), ("scalar, angle", RED, "5 3"), ("scalar, radius", GREEN, "2 3")]
RIGHT = [("B, transverse 1", BLUE, ""), ("B, transverse 2", BLUE, ""), ("B, longitudinal", RED, "5 3"), ("Higgs boson h", GREEN, "2 3")]
for x0, col in ((12, LEFT), (202, RIGHT)):
    for i, (name, color, dash) in enumerate(col):
        y0 = 62 + 48 * i
        d = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<rect x="{x0}" y="{y0}" width="124" height="34" rx="4" fill="none" stroke="{color}" stroke-width="2"{d}/>')
        out.append(f'<text x="{x0 + 62}" y="{y0 + 21}">{name}</text>')
for i in range(4):
    yy = 79 + 48 * i
    out.append(f'<path d="M142 {yy}H194M187 {yy - 4}L194 {yy}L187 {yy + 4}" fill="none" stroke="{INK}"/>')
out.append('<text x="78" y="28">no vacuum value</text><text x="80" y="45">massless A, two scalars</text>')
out.append('<text x="264" y="28">vacuum value v</text><text x="264" y="45">massive B, one scalar</text>')
out.append('<text x="74" y="270">2 + 2 = 4</text><text x="264" y="270">3 + 1 = 4</text>')

# --- Right: amplitudes ---
ticks = "".join(f"M{u(E):.1f} 255v4" for E in (300, 500, 1000, 2000, 3000))
ticks += "".join(f"M420 {v(m):.1f}h-4" for m in (0.1, 1, 10, 100))
out.append(f'<path d="M420 34V255H680{ticks}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{u(bound):.1f} 255V{v(bare(bound)):.1f}H420" fill="none" stroke="{INK}" stroke-width=".8" stroke-dasharray="2 3"/>')
for f, color, dash in ((bare, RED, ' stroke-dasharray="7 4"'), (full, BLUE, "")):
    pts = " ".join(f"{u(E):.1f},{v(f(E)):.1f}" for E in (300 * 10 ** (i / 40) for i in range(41)))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.4"{dash}/>')
out.append(f'<circle cx="{u(bound):.1f}" cy="{v(bare(bound)):.1f}" r="4" fill="{RED}"/>')
out += [f'<text x="{u(E):.1f}" y="272">{E / 1000:g}</text>' for E in (300, 500, 1000, 2000, 3000)]
out += [f'<text x="412" y="{v(m) + 4:.1f}" text-anchor="end">{m:g}</text>' for m in (0.1, 1, 10, 100)]
out.append('<text x="550" y="294">centre-of-mass energy (TeV)</text>')
out.append('<text transform="translate(374 145) rotate(-90)">size of the amplitude</text>')
out.append(f'<text x="{u(560):.1f}" y="{v(38):.1f}" fill="{RED}">no Higgs boson</text>')
out.append(f'<text x="{u(610):.1f}" y="{v(0.38):.1f}" fill="{BLUE}">with a Higgs boson</text>')
out.append(f'<text x="{u(bound) + 5:.1f}" y="{v(1.6):.1f}" text-anchor="start">1.23 TeV</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
