"""An electron in the one-dimensional potential V(x) = -2U cos(2 pi x / a), a = 0.4 nm, U = 1 eV.

The Schroedinger equation is solved by diagonalizing the matrix of the plane waves k + G,
|G| <= 8 (2 pi / a). Left: the three lowest bands in the first Brillouin zone (solid) and the free
parabola folded into it (dashed). Right: the state of the lowest band at k = 0.2 (2 pi / a): real
part of psi (solid), of its plane-wave factor (dashed), and the periodic density |psi|^2 = |u|^2.
Used by content/condensed-matter-physics/electrons-in-solids/blochs-theorem.md.

Run: python figures/condensed-matter-physics/electrons-in-solids/bloch-bands-and-wave-function.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, Y0, Y1 = 700, 330, 276, 34
E0 = 4 * 2.350188513             # hbar^2 (2 pi / a)^2 / 2m in eV
U, M, EMIN, EMAX = 1.0, 8, -1.0, 23.0
G = np.arange(-M, M + 1)


def solve(k):
    """Energies (eV) and plane-wave coefficients; k in units of 2 pi / a."""
    off = np.eye(2 * M + 1, k=1) + np.eye(2 * M + 1, k=-1)
    return np.linalg.eigh(np.diag(E0 * (k + G) ** 2) - U * off)


def x1(k):
    return 56 + (k + 0.5) * 230


def y1(e):
    return Y0 - (e - EMIN) / (EMAX - EMIN) * (Y0 - Y1)


def x2(x):
    return 350 + x * 65.0


def line(xs, ys, color, width=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
    return f'<polyline points="{pts}" stroke="{color}" stroke-width="{width}"{d}/>'


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">', '<g fill="none">']
ks = np.linspace(-0.5, 0.5, 41)
en = np.array([solve(k)[0][:3] for k in ks])
free = np.array([sorted(E0 * (k + G) ** 2)[:3] for k in ks])
edge = solve(0.5)[0]
out.append(f'<rect x="56" y="{y1(edge[1]):.1f}" width="230" height="{y1(edge[0]) - y1(edge[1]):.1f}" '
           f'fill="{RED}" fill-opacity="0.15"/>')
for n in range(3):
    out.append(line(x1(ks), y1(free[:, n]), INK, 1, "5 3"))
    out.append(line(x1(ks), y1(en[:, n]), BLUE, 2.2))
out.append(f'<path d="M56 {Y1 - 6}V{Y0}H292' + "".join(f"M56 {y1(e):.1f}h-4" for e in range(0, 21, 4)) +
           "".join(f"M{x1(k):.1f} {Y0}v4" for k in (-0.5, 0, 0.5)) + f'" stroke="{INK}"/>')
# --- right: wave function over five cells ---
K = 0.2
c = solve(K)[1][:, 0]
c = c * np.sign(c[M])
xs = np.linspace(0, 5, 126)
plane = np.exp(2j * np.pi * K * xs)
u = (c[None, :] * np.exp(2j * np.pi * np.outer(xs, G))).sum(axis=1)
psi = plane * u
YA, YB = 118, 268
out.append(f'<path d="M350 {YA}H675M350 {YB}H675" stroke="{INK}" stroke-width="0.8"/>')
out.append(line(x2(xs), YA - 48 * plane.real, RED, 1.3, "5 3"))
out.append(line(x2(xs), YA - 48 * psi.real, BLUE, 2.2))
out.append(line(x2(xs), YB - 36 * abs(psi) ** 2, GREEN, 2.2))
out.append("</g>")
for j in range(6):
    out.append(f'<circle cx="{x2(j):.1f}" cy="{YA}" r="4"/><circle cx="{x2(j):.1f}" cy="{YB}" r="4"/>')
out.append(text(171, 14, "energy bands", anchor="middle"))
out.append(text(512, 14, "lowest band, k = 0.4 π/a", anchor="middle"))
out += [text(47, y1(e) + 4, str(e), anchor="end") for e in range(0, 21, 4)]
out += [text(x1(-0.5), Y0 + 18, "−π/a", anchor="middle"), text(x1(0), Y0 + 18, "0", anchor="middle"),
        text(x1(0.5), Y0 + 18, "π/a", anchor="middle"), text(171, Y0 + 38, "wave number k", anchor="middle"),
        f'<text transform="translate(18 155) rotate(-90)" text-anchor="middle">energy (eV)</text>',
        text(x1(0), y1((edge[0] + edge[1]) / 2) + 4, "gap", RED, "middle")]
out.append(f'<path d="M364 194h22" stroke="{BLUE}" stroke-width="2.2"/>'
           f'<path d="M476 194h22" stroke="{RED}" stroke-width="1.3" stroke-dasharray="5 3"/>')
out.append(text(391, 198, "Re ψ", BLUE) + text(503, 198, "Re of the plane wave", RED))
out.append(text(512, 296, "density |ψ|², the same in every cell", GREEN, "middle"))
out.append(text(512, 316, "dots: minima of the potential, distance a", INK, "middle"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
