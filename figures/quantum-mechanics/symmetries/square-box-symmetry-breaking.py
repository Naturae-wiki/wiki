"""Levels of an electron in a two-dimensional box as its symmetry is reduced.

Left: square box of side 1 nm. Middle: the same with a centred square bump (side 0.3 nm, height
1 eV), which keeps the symmetry of the square. Right: the box with the bump, stretched along x by 3 %
and compressed along y by the same factor. Energies in eV from diagonalization in 22 x 22 box states.
Used by content/quantum-mechanics/symmetries/degeneracy-and-symmetry.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/symmetries/square-box-symmetry-breaking.py
"""
from pathlib import Path

import numpy as np
from scipy.constants import e, hbar, m_e

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 370
E1 = hbar ** 2 * np.pi ** 2 / (2 * m_e * 1e-18 * e)     # eV, one-dimensional box of 1 nm
M = 22


def levels(v0, ax, ay, w=0.3):
    t, wt = np.polynomial.legendre.leggauss(80)
    t, wt = t * w / 2, wt * w / 2
    n = np.arange(1, M + 1)

    def overlap(a):
        f = np.sqrt(2 / a) * np.sin(np.outer(n, np.pi * (t / a + 0.5)))
        return (f * wt) @ f.T

    kin = E1 * (n[:, None] ** 2 / ax ** 2 + n[None] ** 2 / ay ** 2)
    return np.linalg.eigvalsh(np.diag(kin.ravel()) + v0 * np.kron(overlap(ax), overlap(ay)))[:8]


def fy(v):
    return 338 - (v - 0.5) / 4.8 * 262


COLS = [(130, "square box", "C", levels(0, 1, 1)), (335, "square bump added", "C", levels(1, 1, 1)),
        (540, "also stretched", "R", levels(1, 1.03, 1 / 1.03))]
# levels 0..7: (1,1) | (1,2),(2,1) | (2,2) | (1,3),(3,1) | (2,3),(3,2)
STYLE = [(INK, ""), (BLUE, ""), (BLUE, ""), (INK, ""), (RED, "8 3"), (RED, "8 3"), (BLUE, ""), (BLUE, "")]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<path d="M48 76V340' + "".join(f"M48 {fy(v):.1f}h-4" for v in range(1, 6)) + f'" stroke="{INK}" fill="none"/>',
       f'<text transform="translate(16 207) rotate(-90)" text-anchor="middle">energy (eV)</text>',
       '<g text-anchor="end">' + "".join(f'<text x="41" y="{fy(v) + 4:.1f}">{v}</text>' for v in range(1, 6)) + "</g>"]
for k, (xc, name, _, E) in enumerate(COLS):
    print(name, np.round(E, 3))
    w, h = (34, 34) if k < 2 else (44, 27)
    out.append(f'<rect x="{xc - w / 2}" y="{41 - h / 2}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    if k:
        out.append(f'<rect x="{xc - 5}" y="36" width="10" height="10" fill="{GREEN}"/>')
    out.append(f'<text x="{xc}" y="14" text-anchor="middle">{name}</text>')
    i = 0
    while i < 8:
        g = 2 if i < 7 and abs(E[i + 1] - E[i]) < 1e-6 else 1
        color, dash = STYLE[i]
        y, d = fy(E[i]), f' stroke-dasharray="{dash}"' if dash else ""
        path = f"M{xc - 52} {y:.1f}h48M{xc + 4} {y:.1f}h48" if g == 2 else f"M{xc - 24} {y:.1f}h48"
        out.append(f'<path d="{path}" stroke="{color}" stroke-width="3"{d}/>')
        near = [E[j] - E[i] for j in (i - 1, i + 1) if 0 <= j < 8 and 1e-6 < abs(E[j] - E[i]) < 0.25]
        shift = 0 if not near else (-3 if near[0] < 0 else 5)       # keep close labels apart
        out.append(f'<text x="{xc + 58}" y="{y + 4 + shift:.1f}">{E[i]:.2f}</text>')
        i += g
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
