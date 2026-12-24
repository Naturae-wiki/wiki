"""De Broglie waves: closing condition on an orbit, and wavelength against kinetic energy.

Left: a wave around a circle with 4 wavelengths (closes) and with 4.4 (does not).
Right: lambda = h c / sqrt(K^2 + 2 K m c^2) for an electron and a neutron, log-log axes.
Used by content/quantum-mechanics/origins/de-broglie-hypothesis.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/origins/de-broglie-hypothesis.py
"""
from math import cos, log10, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
HC = 1239.841984            # eV nm
MC2 = {"electron": 510998.95, "neutron": 939565420.0}  # rest energies, eV
W, H = 700, 330
CX, CY, R, AMP = 150, 150, 92, 17
Y0 = 270


def lam(k, mc2):
    return HC / sqrt(k * k + 2 * k * mc2)


def ring(n):
    pts = []
    for j in range(121):
        t = 2 * pi * j / 120
        r = R + AMP * sin(n * t)
        pts.append(f"{CX + r * cos(t):.1f},{CY - r * sin(t):.1f}")
    return " ".join(pts)


def xk(k):                  # kinetic energy in eV, 1e-3 to 1e6
    return 400 + (log10(k) + 3) / 9 * 280


def yl(v):                  # wavelength in nm, 1e-4 to 1e2
    return Y0 - (log10(v) + 4) / 6 * 236


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']
# --- Left ---
out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{INK}" stroke-width=".8" stroke-dasharray="1 3"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="4" fill="{INK}"/>')
out.append(f'<polyline points="{ring(4.4)}" fill="none" stroke="{RED}" stroke-width="1.6" stroke-dasharray="6 4"/>')
out.append(f'<polyline points="{ring(4)}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
xe = CX + R + AMP * sin(2 * pi * 4.4)
out.append(f'<path d="M{CX + R} {CY}H{xe:.1f}" stroke="{RED}" stroke-width="3"/>')
out.append(f'<circle cx="{CX + R}" cy="{CY}" r="4" fill="{BLUE}"/><circle cx="{xe:.1f}" cy="{CY}" r="4" fill="white" stroke="{RED}" stroke-width="1.6"/>')
out.append(f'<text x="{xe + 10:.0f}" y="{CY - 2}" fill="{RED}">mismatch</text>'
           f'<text x="{xe + 10:.0f}" y="{CY + 13}" fill="{RED}">after a turn</text>')
out.append(f'<path d="M40 288h28" stroke="{BLUE}" stroke-width="2.4"/>'
           f'<path d="M40 308h28" stroke="{RED}" stroke-width="1.6" stroke-dasharray="6 4"/>')
out.append(f'<text x="76" y="292">2πr = 4λ: the wave closes</text>'
           f'<text x="76" y="312">2πr = 4.4λ: it does not</text>')
# --- Right ---
out.append(f'<rect x="{xk(1e-3):.0f}" y="{yl(.5):.1f}" width="{xk(1e6) - xk(1e-3):.0f}" '
           f'height="{yl(.1) - yl(.5):.1f}" fill="{GREEN}" opacity=".22"/>')
out.append(f'<path d="M400 {yl(100):.1f}V{Y0}H680' + "".join(f"M{xk(10.0 ** p):.1f} {Y0}v4" for p in range(-3, 7))
           + "".join(f"M400 {yl(10.0 ** p):.1f}h-4" for p in range(-4, 3)) + f'" fill="none" stroke="{INK}"/>')
for name, col, dash in (("electron", BLUE, ""), ("neutron", RED, "7 4")):
    ks = [10 ** (-3 + 9 * j / 60) for j in range(61)]
    pts = " ".join(f"{xk(k):.1f},{yl(lam(k, MC2[name])):.1f}" for k in ks if lam(k, MC2[name]) >= 1e-4)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2"{d}/>')
KN = .5 * MC2["neutron"] * (2200 / 299792458) ** 2
out.append(f'<circle cx="{xk(100):.1f}" cy="{yl(lam(100, MC2["electron"])):.1f}" r="4.5" fill="{BLUE}"/>')
out.append(f'<rect x="{xk(KN) - 4.5:.1f}" y="{yl(lam(KN, MC2["neutron"])) - 4.5:.1f}" width="9" height="9" fill="{RED}"/>')
out.append(f'<text x="{xk(1.5):.0f}" y="{yl(4):.0f}" fill="{BLUE}">electron</text>'
           f'<text x="{xk(1):.0f}" y="{yl(.0075):.0f}" text-anchor="end" fill="{RED}">neutron</text>')
out.append(f'<text x="{xk(180):.0f}" y="{yl(.2) + 4:.0f}">atomic spacings</text>')
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
out.append('<g text-anchor="middle">')
for p in (-3, 0, 3, 6):
    out.append(f'<text x="{xk(10.0 ** p):.1f}" y="{Y0 + 18}">{"1" if p == 0 else "10" + str(p).translate(SUP)}</text>')
out.append(f'<text x="540" y="{Y0 + 40}">kinetic energy K (eV)</text>')
out.append(f'<text transform="translate(358 152) rotate(-90)">wavelength λ (nm)</text></g>')
for p in (-4, -2, 0, 2):
    out.append(f'<text x="392" y="{yl(10.0 ** p) + 4:.1f}" text-anchor="end">'
               f'{"1" if p == 0 else "10" + str(p).translate(SUP)}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
