"""Left: five electrons of equal spin in a box of length L = 1 nm, in the determinant of the states
n = 1..5. Density of the other four when one is found at x0 = 0.4 nm, compared with the total
density: the difference is the exchange hole. Right: energies of the helium configuration 1s2s
in first order (hydrogen-like orbitals, Z = 2): J raises the level and K splits it.
Used by content/quantum-mechanics/identical-particles/slater-determinants.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/identical-particles/slater-exchange.py
"""
from math import pi, sin, sqrt
from pathlib import Path

from scipy.constants import physical_constants

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 320
N, XZ = 5, 0.4
HA = physical_constants["Hartree energy in eV"][0]
E0, J, K = -2.5 * HA, 34 / 81 * HA, 32 / 729 * HA


def gamma(x, y):
    """One-particle density matrix of the determinant (1/nm)."""
    return sum(2 * sin(n * pi * x) * sin(n * pi * y) for n in range(1, N + 1))


def rho(x):
    return gamma(x, x)


def conditional(x):
    return rho(x) - gamma(x, XZ) ** 2 / rho(XZ)


XA, XB, Y0, Y1 = 52, 330, 262, 44


def ax(x):
    return XA + x * (XB - XA)


def ay(d):
    return Y0 - d / 8 * (Y0 - Y1)


def ey(en):
    return Y1 + 6 + (-54.5 - en) / 14.5 * (Y0 - Y1 - 6)


def path(pts):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def main():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    xs = [i / 80 for i in range(81)]
    up = path((ax(x), ay(rho(x))) for x in xs)
    down = "L".join(f"{ax(x):.1f} {ay(conditional(x)):.1f}" for x in reversed(xs))
    o.append(f'<path d="{up}L{down}Z" fill="#e9e4da"/>')
    o.append(f'<g fill="none" stroke="{INK}"><path d="M{XA} {Y1}V{Y0}H{XB}V{Y1}'
             + "".join(f"M{ax(i / 5):.1f} {Y0}v4" for i in range(6))
             + "".join(f"M{XA} {ay(v):.1f}h-4" for v in range(0, 9, 2)) + '"/>'
             f'<path d="M{ax(XZ):.1f} {Y0}V{Y1 + 6}" stroke-dasharray="1 3"/>'
             f'<path d="{up}" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="6 4"/>'
             f'<path d="{path((ax(x), ay(conditional(x))) for x in xs)}" stroke="{RED}" stroke-width="2.2"/></g>')
    for i in range(6):
        o.append(f'<text x="{ax(i / 5):.1f}" y="{Y0 + 17}" text-anchor="middle">{i / 5:.1f}</text>')
    for v in range(0, 9, 2):
        o.append(f'<text x="{XA - 8}" y="{ay(v) + 4:.1f}" text-anchor="end">{v}</text>')
    o.append(f'<text x="{(XA + XB) / 2}" y="{Y0 + 39}" text-anchor="middle">position x (nm)</text>')
    o.append(f'<text transform="translate(18 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">density (nm⁻¹)</text>')
    o.append(f'<path d="M52 16h26" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="6 4"/><text x="83" y="20">all five</text>'
             f'<path d="M150 16h26" stroke="{RED}" stroke-width="2.2"/><text x="181" y="20">other four, one at 0.4 nm</text>')
    # right panel
    cols = ((400, 455), (485, 540), (570, 625))
    e1, em, ep = E0 + J, E0 + J - K, E0 + J + K
    o.append(f'<g fill="none" stroke="{INK}"><path d="M{cols[0][1]} {ey(E0):.1f}L{cols[1][0]} {ey(e1):.1f}'
             f'M{cols[1][1]} {ey(e1):.1f}L{cols[2][0]} {ey(em):.1f}M{cols[1][1]} {ey(e1):.1f}L{cols[2][0]} {ey(ep):.1f}" stroke-dasharray="2 3"/>')
    for (a, b), en, col in ((cols[0], E0, INK), (cols[1], e1, GREEN), (cols[2], em, RED), (cols[2], ep, BLUE)):
        o.append(f'<path d="M{a} {ey(en):.1f}H{b}" stroke="{col}" stroke-width="2.6"/>')
    o.append("</g>")
    for x, en, dy in ((427, E0, 17), (512, e1, 17), (597, em, 17), (597, ep, -8)):
        o.append(f'<text x="{x}" y="{ey(en) + dy:.1f}" text-anchor="middle">−{-en:.1f}</text>')
    o.append(f'<text x="597" y="{ey(ep) - 24:.1f}" text-anchor="middle" fill="{BLUE}">singlet, +K</text>'
             f'<text x="597" y="{ey(em) + 33:.1f}" text-anchor="middle" fill="{RED}">triplet, −K</text>')
    for x, a, b in ((427, "no", "repulsion"), (512, "with J", ""), (597, "with J", "and K")):
        o.append(f'<text x="{x}" y="{Y0 + 23}" text-anchor="middle">{a}</text><text x="{x}" y="{Y0 + 39}" text-anchor="middle">{b}</text>')
    o.append('<text x="385" y="20">helium 1s2s, energy (eV)</text>')
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
