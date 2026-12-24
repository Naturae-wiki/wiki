"""Energy curves of the hydrogen molecule from hand-solvable trial functions.

Left: Heitler-London singlet and triplet, and the molecular-orbital function with both electrons in
the bonding orbital, all built from unscaled hydrogen 1s orbitals. Energies are measured from two
separate atoms; the square marks the measured minimum. Right: the MO function is an equal mixture of
covalent and ionic terms; the best mixture has an ionic share that vanishes at large distance.
Used by content/atomic-molecular-optical-physics/molecules/hydrogen-molecule.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/molecules/h2-heitler-london-curves.py
"""
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.special import expi

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 330
HARTREE, BOHR = 27.211386, 0.0529177   # eV, nm


def integrals(r):
    """Overlap, one-electron J and K, and the two-electron integrals (AA|BB), (AA|AB), (AB|AB)."""
    e = np.exp
    s, t = e(-r) * (1 + r + r * r / 3), e(r) * (1 - r + r * r / 3)
    j, k = (1 - (1 + r) * e(-2 * r)) / r, e(-r) * (1 + r)
    j2 = 1 / r - e(-2 * r) * (1 / r + 11 / 8 + 3 * r / 4 + r * r / 6)
    mix = e(-r) * (r + 1 / 8 + 5 / (16 * r)) - e(-3 * r) * (1 / 8 + 5 / (16 * r))
    k2 = (-e(-2 * r) * (-25 / 8 + 23 * r / 4 + 3 * r * r + r**3 / 3)
          + 6 / r * (s * s * (np.euler_gamma + np.log(r)) + t * t * expi(-4 * r)
                     - 2 * s * t * expi(-2 * r))) / 5
    return s, j, k, j2, mix, k2


def heitler_london(r, sign):
    s, j, k, j2, _, k2 = integrals(r)
    return (1 / r + j2 - 2 * j + sign * (s * s / r + k2 - 2 * s * k)) / (1 + sign * s * s)


def molecular_orbital(r):
    s, j, k, j2, mix, k2 = integrals(r)
    return 1 / r - 2 * (j + k) / (1 + s) + (5 / 8 + j2 + 4 * mix + 2 * k2) / (2 * (1 + s) ** 2)


def ionic_ratio(r):
    """Best ratio c of ionic (AA+BB) to covalent (AB+BA) terms: root of the 2x2 secular problem."""
    s, j, k, j2, mix, k2 = integrals(r)
    one = -1 / 2 - j                       # <A|h|A>, with <A|h|B> below; r repulsion left out
    two = -s / 2 - k
    hcc = 2 * (2 * one + 2 * s * two + j2 + k2)
    hii = 2 * (2 * one + 2 * s * two + 5 / 8 + k2)
    hci = 2 * (2 * two + 2 * s * one + 2 * mix)
    ncc, nci = 2 * (1 + s * s), 4 * s
    f = lambda c: (hcc + 2 * c * hci + c * c * hii) / (ncc * (1 + c * c) + 2 * c * nci)
    return minimize_scalar(f, bounds=(0, 1), method="bounded", options={"xatol": 1e-8}).x


def px(nm):
    return 58 + nm / 0.42 * 300


def py(ev):
    return 34 + (9 - ev) / 15 * 236


def qx(nm):
    return 440 + nm / 0.42 * 222


def qy(c):
    return 270 - c / 1.1 * 236


def poly(points, color, dash=""):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" stroke="{color}" stroke-width="2"{extra}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M{px(0)} 34V270H{px(.42):.0f}M{qx(0)} 34V270H{qx(.42):.0f}'
       + "".join(f"M{px(0)} {py(k):.1f}h-4" for k in range(-4, 9, 2))
       + "".join(f"M{px(k / 10):.1f} 270v4M{qx(k / 10):.1f} 270v4" for k in range(5))
       + "".join(f"M{qx(0)} {qy(k / 4):.1f}h-4" for k in range(5)) + '"/>',
       f'<path d="M{px(0)} {py(0):.1f}H{px(.42):.0f}" stroke-dasharray="1 3"/>']
curves = [(lambda r: heitler_london(r, 1), BLUE, ""), (lambda r: heitler_london(r, -1), RED, "7 4"),
          (molecular_orbital, GREEN, "2 3")]
dots = []
for f, color, dash in curves:
    start = brentq(lambda r: f(r) * HARTREE - 9, 0.3, 1.6)
    grid = np.concatenate([[start], np.arange(np.ceil(start * 10) / 10 + 0.05, 7.9, 0.12)])
    out.append(poly([(px(r * BOHR), py(f(r) * HARTREE)) for r in grid], color, dash))
    if color != RED:
        m = minimize_scalar(f, bounds=(1, 2.5), method="bounded")
        dots.append((m.x * BOHR, m.fun * HARTREE, color))
        print("minimum", m.x, m.x * BOHR, m.fun * HARTREE)
grid = np.arange(1.1, 7.9, 0.15)      # below about 1 bohr the best ratio is not positive
out.append(poly([(qx(r * BOHR), qy(ionic_ratio(r))) for r in grid], BLUE))
out.append(poly([(qx(0), qy(1)), (qx(.415), qy(1))], GREEN, "2 3"))
out.append(poly([(qx(0), qy(0)), (qx(.415), qy(0))], BLUE, "9 5"))
print("ionic ratio at 0.0741 nm", ionic_ratio(0.0741 / BOHR))
out.append("</g>")
for x, y, color in dots:
    out.append(f'<circle cx="{px(x):.1f}" cy="{py(y):.1f}" r="4" fill="{color}"/>')
out.append(f'<rect x="{px(.0741) - 4.5:.1f}" y="{py(-4.75) - 4.5:.1f}" width="9" height="9"/>'
           f'<text x="{px(.0741) + 11:.1f}" y="{py(-4.75) + 5:.1f}">measured minimum</text>')
out.append(f'<text x="{px(.118):.1f}" y="{py(5.1):.1f}" fill="{RED}">HL triplet</text>'
           f'<text x="{px(.26):.1f}" y="{py(3.4):.1f}" fill="{GREEN}">molecular orbital</text>'
           f'<text x="{px(.17):.1f}" y="{py(-2.0):.1f}" fill="{BLUE}">HL singlet</text>')
out.append(f'<text x="{qx(.03):.1f}" y="{qy(1) - 7:.1f}" fill="{GREEN}">molecular orbital: 1</text>'
           f'<text x="{qx(.16):.1f}" y="{qy(.21):.1f}" fill="{BLUE}">best mixture</text>'
           f'<text x="{qx(.21):.1f}" y="{qy(.1):.1f}" fill="{BLUE}">Heitler-London: 0</text>')
out.append('<g text-anchor="middle">')
out += [f'<text x="{f(k / 10):.1f}" y="288">{k / 10:.1f}</text>' for k in range(5) for f in (px, qx)]
out.append(f'<text x="{px(.21):.1f}" y="312">proton distance R (nm)</text>'
           f'<text x="{qx(.21):.1f}" y="312">proton distance R (nm)</text>'
           f'<text transform="translate(16 152) rotate(-90)">energy relative to 2 H (eV)</text>'
           f'<text transform="translate(394 152) rotate(-90)">ionic / covalent amplitude</text></g>')
out.append('<g text-anchor="end">')
out += [f'<text x="{px(0) - 8}" y="{py(k) + 4:.1f}">{str(k).replace("-", "−")}</text>' for k in range(-4, 9, 2)]
out += [f'<text x="{qx(0) - 8}" y="{qy(k / 4) + 4:.1f}">{k / 4:g}</text>' for k in range(5)]
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
