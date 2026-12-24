"""Decay in flight of charged pions, and the line shape of an unstable particle.

Left: fraction of a pion beam surviving after a distance x, exp(-x m/(p tau)) with c tau = 7.8045 m.
Right: Breit-Wigner energy distribution of the Z boson, M = 91.188 GeV and width 2.495 GeV,
normalized to its maximum; the full width at half maximum is the decay width.
Used by content/particle-physics/overview/particle-decays.md.

Run: python figures/particle-physics/overview/decay-in-flight-and-width.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 700, 330
Y0, Y1 = 270, 36
M_PI, CTAU = 0.13957, 7.8045
MZ, GZ = 91.188, 2.495


def x1(d): return 50 + d / 100 * 270
def x2(e): return 410 + (e - 84) / 14 * 276
def y(f): return Y0 - f * (Y0 - Y1)
def bw(e): return (GZ / 2) ** 2 / ((e - MZ) ** 2 + (GZ / 2) ** 2)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">']
t = "".join(f"M{x1(k * 20):.1f} {Y0}v4" for k in range(6)) + "".join(f"M{x2(e):.1f} {Y0}v4" for e in range(84, 99, 2))
t += "".join(f"M{x} {y(k / 4):.1f}h-4" for x in (50, 410) for k in range(5))
out.append(f'<path d="M50 {Y1 - 8}V{Y0}H324M410 {Y1 - 8}V{Y0}H690{t}"/>')
for p, color, dash in ((10, BLUE, ""), (1, RED, "7 4"), (0.2, GREEN, "2 3")):
    L = p / M_PI * CTAU
    s = " ".join(f"{x1(d):.1f},{y(exp(-d / L)):.1f}" for d in range(0, 101, 2))
    out.append(f'<polyline points="{s}" stroke="{color}" stroke-width="2"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
out.append(f'<path d="M50 {y(exp(-1)):.1f}H{x1(1 / M_PI * CTAU):.1f}V{Y0}" stroke-width=".8" stroke-dasharray="1 3"/>')
s = " ".join(f"{x2(84 + k * .1):.1f},{y(bw(84 + k * .1)):.1f}" for k in range(141))
out.append(f'<polyline points="{s}" stroke="{BLUE}" stroke-width="2"/>')
a, b, h = x2(MZ - GZ / 2), x2(MZ + GZ / 2), y(.5)
out.append(f'<path d="M{a:.1f} {h:.1f}H{b:.1f}M{a + 6:.1f} {h - 3:.1f}l-6 3l6 3M{b - 6:.1f} {h - 3:.1f}l6 3l-6 3" stroke="{RED}"/>'
           f'<path d="M{x2(MZ):.1f} {Y0}V{y(1):.1f}" stroke-width=".8" stroke-dasharray="1 3"/></g>')
out.append(f'<text x="{b + 8:.1f}" y="{h + 4:.1f}" fill="{RED}">Γ = 2.495 GeV</text>')
out.append(f'<text x="{x2(MZ) + 14:.1f}" y="{y(1) + 6:.1f}">M = 91.19 GeV</text>')
out.append(f'<text x="205" y="48" fill="{BLUE}">p = 10 GeV/c</text><text x="185" y="146" fill="{RED}">p = 1 GeV/c</text>'
           f'<text x="100" y="212" fill="{GREEN}">0.2 GeV/c</text>')
out.append(f'<text x="{x1(56) + 5:.1f}" y="{Y0 - 6}" font-size="11">55.9 m</text>')
out.append('<g text-anchor="middle">')
for k in range(6):
    out.append(f'<text x="{x1(k * 20):.1f}" y="{Y0 + 17}">{k * 20}</text>')
for e in range(84, 99, 2):
    out.append(f'<text x="{x2(e):.1f}" y="{Y0 + 17}">{e}</text>')
out.append(f'<text x="185" y="{Y0 + 38}">distance from the source (m)</text><text x="548" y="{Y0 + 38}">energy E (GeV)</text>')
out.append('<text x="185" y="16" font-weight="bold">charged pions in flight</text><text x="548" y="16" font-weight="bold">line shape of the Z boson</text>')
out.append('<text transform="translate(14 153) rotate(-90)">surviving fraction</text>'
           '<text transform="translate(372 153) rotate(-90)">relative probability</text>')
out.append('</g><g text-anchor="end">')
for x in (43, 403):
    for k in range(5):
        out.append(f'<text x="{x}" y="{y(k / 4) + 4:.1f}">{k / 4:g}</text>')
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
