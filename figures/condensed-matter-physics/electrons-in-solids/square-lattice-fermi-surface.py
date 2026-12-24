"""Fermi surface of a square lattice with two electrons per cell, free and nearly free.

Potential energy V = -2U [cos(2 pi x/a) + cos(2 pi y/a)], a = 0.4 nm, U = 0.25 eV. It is separable:
the bands are sums e_m(kx) + e_n(ky) of one-dimensional bands, found with 17 plane waves. The Fermi
energy makes the empty area of band 1 equal to the filled area of band 2.
Used by content/condensed-matter-physics/electrons-in-solids/fermi-surfaces.md.

Needs numpy.
Run: python figures/condensed-matter-physics/electrons-in-solids/square-lattice-fermi-surface.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H, R, CY = 720, 300, 70, 150      # R: pixels per pi/a
CX = (125, 360, 595)
KIN = 0.0380998 / 0.4**2             # hbar^2 / (2 m a^2) in eV
U = 0.25


def bands(s):
    """Two lowest 1D levels in eV at k = s pi/a."""
    g = np.arange(-8, 9)
    h = np.diag(KIN * np.pi**2 * (s + 2 * g) ** 2) - U * (np.eye(17, k=1) + np.eye(17, k=-1))
    return np.linalg.eigvalsh(h)[:2]


S = np.linspace(0, 1, 1001)
E1, E2 = np.array([bands(s) for s in S]).T
fine = (np.arange(500) + 0.5) / 500
e1, e2 = np.interp(fine, S, E1), np.interp(fine, S, E2)


def pockets(ef):
    """Empty fraction of band 1 and filled fraction of band 2."""
    return ((e1[:, None] + e1 > ef).mean(),
            (np.minimum(e2[:, None] + e1, e1[:, None] + e2) < ef).mean())


lo, hi = 2.6, 4.1
for _ in range(40):
    EF = (lo + hi) / 2
    holes, electrons = pockets(EF)
    lo, hi = (EF, hi) if holes > electrons else (lo, EF)
print(f"EF = {EF:.3f} eV, pockets {holes:.4f} {electrons:.4f} of the zone")


def path(pts, extra):
    return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}Z" {extra}/>'


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


HATCH = ('<defs><pattern id="h" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         f'<path d="M0 0V6" stroke="{RED}" stroke-width="1.5"/></pattern></defs>')
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">', HATCH]
zone = lambda c: f'<rect x="{c - R}" y="{CY - R}" width="{2 * R}" height="{2 * R}" fill="none" stroke="{INK}" stroke-dasharray="5 3"/>'
# 1: free circle, radius sqrt(4 pi)/a
r = np.sqrt(4 / np.pi) * R
out += [f'<circle cx="{CX[0]}" cy="{CY}" r="{r:.1f}" fill="{BLUE}" fill-opacity="0.18" stroke="{BLUE}" stroke-width="2.2"/>', zone(CX[0])]
# 2: band 1 around the corner M; p, q = distance from M in units of pi/a
top = 1 - np.interp(EF - E1[-1], E1, S)            # tip of the star along the zone boundary
p = np.linspace(0, top, 30)
q = 1 - np.interp(EF - np.interp(1 - p, S, E1), E1, S)
quarter = list(zip(p, q))
star = quarter + [(x, -y) for x, y in quarter[::-1]] + [(-x, -y) for x, y in quarter] + [(-x, y) for x, y in quarter[::-1]]
out.append(f'<rect x="{CX[1] - R}" y="{CY - R}" width="{2 * R}" height="{2 * R}" fill="{BLUE}" fill-opacity="0.18"/>')
out.append(path([(CX[1] + x * R, CY - y * R) for x, y in star], f'fill="white" stroke="{RED}" stroke-width="2.2"'))
out.append(path([(CX[1] + x * R, CY - y * R) for x, y in star], 'fill="url(#h)" fill-opacity="0.6"'))
out.append(f'<path d="M{CX[1]} {CY - R - 8}V{CY + R + 8}M{CX[1] - R - 8} {CY}H{CX[1] + R + 8}" fill="none" stroke="{INK}" stroke-dasharray="5 3"/>')
# 3: band 2, pockets around the four edge midpoints X; u along the edge, d away from it
umax = np.interp(EF - E2[-1], E1, S)
u = np.linspace(0, umax, 30)
d = 1 - np.interp(EF - np.interp(u, S, E1), E2[::-1], S[::-1])
half = list(zip(u, d))
lens = half + [(x, -y) for x, y in half[::-1]] + [(-x, -y) for x, y in half] + [(-x, y) for x, y in half[::-1]]
for sx, sy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
    out.append(path([(CX[2] + (sx + (y if sx else x)) * R, CY + (sy + (x if sx else y)) * R) for x, y in lens],
                    f'fill="{BLUE}" fill-opacity="0.18" stroke="{BLUE}" stroke-width="2.2"'))
out.append(zone(CX[2]))
for c, name in ((CX[0], "Γ"), (CX[1], "M"), (CX[2], "Γ")):
    out += [f'<circle cx="{c}" cy="{CY}" r="2.5"/>', text(c + (10 if name == "Γ" else 32), CY - 6 if name == "Γ" else CY + 26, name)]
out += [text(CX[2] + R + 22, CY + 4, "X"), f'<circle cx="{CX[2] + R}" cy="{CY}" r="2.5"/>',
        text(CX[0], 24, "free electrons"), text(CX[1], 24, "band 1, centred on M"),
        text(CX[2], 24, "band 2, centred on Γ"), text(CX[0], 256, "filled circle, radius 1.13 π/a", BLUE),
        text(CX[1], 256, "hatched: empty states (holes)", RED), text(CX[2], 256, "shaded: filled states (electrons)", BLUE),
        text(CX[1], 282, "dashed: boundary of the first Brillouin zone"), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
