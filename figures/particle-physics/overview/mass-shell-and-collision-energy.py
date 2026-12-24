"""Energy-momentum relation and the energy available in a collision (natural units).

Left: E = sqrt(p^2 + m^2) for the photon, charged pion, kaon and proton. Right: centre-of-mass
energy of a proton-proton collision against beam energy, for a proton target at rest,
sqrt(2 m^2 + 2 E m), and for two equal opposite beams, 2E.
Used by content/particle-physics/overview/relativistic-kinematics.md.

Run: python figures/particle-physics/overview/mass-shell-and-collision-energy.py
"""
from math import log10, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 700, 330
Y0, Y1 = 270, 34
MP = 0.938272


def x1(p): return 50 + p / 2 * 250
def y1(e): return Y0 - e / 2.4 * (Y0 - Y1)
def x2(e): return 410 + log10(e) / 5 * 275
def y2(s): return Y0 - log10(s) / 5 * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">']
t = "".join(f"M{x1(k / 2):.1f} {Y0}v4" for k in range(5)) + "".join(f"M50 {y1(k / 2):.1f}h-4" for k in range(5))
t += "".join(f"M{x2(10 ** k):.1f} {Y0}v4M410 {y2(10 ** k):.1f}h-4" for k in range(6))
out.append(f'<path d="M50 {Y1 - 6}V{Y0}H304M410 {Y1 - 6}V{Y0}H690{t}"/>')
for m, color, dash in ((0, INK, "2 3"), (0.13957, GREEN, "9 3 2 3"), (0.49368, RED, "7 4"), (MP, BLUE, "")):
    s = " ".join(f"{x1(k / 20):.1f},{y1(sqrt((k / 20) ** 2 + m * m)):.1f}" for k in range(41))
    out.append(f'<polyline points="{s}" stroke="{color}" stroke-width="2"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
ft = [MP * 10 ** (k * log10(1e5 / MP) / 40) for k in range(41)]
ft = [e for e in ft if e >= 1] + [1e5]
out.append(f'<polyline points="{" ".join(f"{x2(e):.1f},{y2(sqrt(2 * MP * MP + 2 * e * MP)):.1f}" for e in ft)}" '
           f'stroke="{RED}" stroke-width="2" stroke-dasharray="7 4"/>')
out.append(f'<path d="M{x2(1):.1f} {y2(2):.1f}L{x2(5e4):.1f} {y2(1e5):.1f}" stroke="{BLUE}" stroke-width="2"/>')
e = 6800
out.append(f'<path d="M{x2(e):.1f} {Y0}V{y2(2 * e):.1f}" stroke-width=".8" stroke-dasharray="1 3"/></g>')
out.append(f'<circle cx="{x2(e):.1f}" cy="{y2(2 * e):.1f}" r="4.5" fill="{BLUE}"/>')
sf = sqrt(2 * MP * MP + 2 * e * MP)
out.append(f'<rect x="{x2(e) - 4:.1f}" y="{y2(sf) - 4:.1f}" width="8" height="8" fill="{RED}"/>')
out.append(f'<text x="{x2(e) - 8:.1f}" y="{y2(2 * e) - 6:.1f}" text-anchor="end">LHC, 13.6 TeV</text>')
out.append(f'<text x="{x2(e) + 8:.1f}" y="{y2(sf) + 17:.1f}">113 GeV</text>')
out.append(f'<text x="425" y="128" fill="{BLUE}">two equal beams</text>')
out.append(f'<text x="486" y="246" fill="{RED}">proton target at rest</text>')
for s, yy, c in (("proton", y1(MP) - 13, BLUE), ("kaon", y1(.494) - 13, RED), ("pion", y1(.14) - 17, GREEN)):
    out.append(f'<text x="56" y="{yy:.1f}" fill="{c}">{s}</text>')
out.append(f'<text x="118" y="{Y0 - 26}">photon, E = p</text>')
out.append('<g text-anchor="middle">')
for k in range(5):
    out.append(f'<text x="{x1(k / 2):.1f}" y="{Y0 + 17}">{k / 2:g}</text>')
SUP = "⁰¹²³⁴⁵"
for k in range(6):
    out.append(f'<text x="{x2(10 ** k):.1f}" y="{Y0 + 17}">10{SUP[k]}</text>')
out.append(f'<text x="175" y="{Y0 + 38}">momentum p (GeV)</text><text x="548" y="{Y0 + 38}">energy of each beam proton (GeV)</text>')
out.append(f'<text x="175" y="16" font-weight="bold">energy and momentum</text>')
out.append(f'<text x="548" y="16" font-weight="bold">energy available in pp collisions</text>')
out.append(f'<text transform="translate(16 152) rotate(-90)">energy E (GeV)</text>')
out.append(f'<text transform="translate(366 152) rotate(-90)">centre-of-mass energy √s (GeV)</text>')
out.append('</g><g text-anchor="end">')
for k in range(5):
    out.append(f'<text x="43" y="{y1(k / 2) + 4:.1f}">{k / 2:g}</text>')
for k in range(6):
    out.append(f'<text x="403" y="{y2(10 ** k) + 4:.1f}">10{SUP[k]}</text>')
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
