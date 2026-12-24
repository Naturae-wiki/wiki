"""Two views of a dynamo.

Left: the stretch-twist-fold cycle, which doubles the flux through a loop (a sketch).
Right: computed growth rate of the magnetic field in the Roberts flow
u = U (cos ky, sin kx, sin ky + cos kx), against the magnetic Reynolds number U/(k eta_m), for two
wavenumbers of the field along z, and for the same flow without its z component, which is not a
dynamo. Each point is the largest real part of the eigenvalues of the induction equation in a
truncated Fourier basis.
Used by content/plasma-physics/magnetohydrodynamics/dynamo-theory.md.

Writes a small hand-built SVG (no matplotlib) next to this script. Needs numpy.
"""
from math import cos, log10, pi, sin
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 330


def growth(rm, kz, n_max, with_uz=1.0):
    """Largest growth rate in units of kU; field proportional to exp(i kz z), k = 1."""
    side = 2 * n_max + 1
    size = side * side
    modes = [(m, n) for m in range(-n_max, n_max + 1) for n in range(-n_max, n_max + 1)]
    w = with_uz
    flow = {(0, 1): (0.5, 0, -0.5j * w), (0, -1): (0.5, 0, 0.5j * w),
            (1, 0): (0, -0.5j, 0.5 * w), (-1, 0): (0, 0.5j, 0.5 * w)}
    a = np.zeros((2 * size, 2 * size), complex)   # unknowns bx, by; bz follows from div b = 0
    for i, (m, n) in enumerate(modes):
        for (p, q), u in flow.items():
            mm, nn = m - p, n - q
            if abs(mm) > n_max or abs(nn) > n_max:
                continue
            j = (mm + n_max) * side + nn + n_max
            for c, (bx, by) in enumerate(((1, 0), (0, 1))):
                e = np.cross(u, (bx, by, -(mm * bx + nn * by) / kz))
                a[i, c * size + j] += 1j * (n * e[2] - kz * e[1])
                a[size + i, c * size + j] += 1j * (kz * e[0] - m * e[2])
        for c in (0, 1):
            a[c * size + i, c * size + i] -= (m * m + n * n + kz * kz) / rm
    return np.linalg.eigvals(a).real.max()


def head(x, y, dx, dy, color, size=9):
    """Filled arrowhead with its tip at (x, y), pointing along the unit vector (dx, dy)."""
    bx, by = x - size * dx, y - size * dy
    return (f'<path d="M{x:.1f} {y:.1f}L{bx - size / 2 * dy:.1f} {by + size / 2 * dx:.1f}'
            f'L{bx + size / 2 * dy:.1f} {by - size / 2 * dx:.1f}z" fill="{color}"/>')


def loop(f, width, marks, n=48):
    """Closed tube along the curve f(t), 0 <= t < 2 pi, with arrowheads at the given t."""
    pts = " ".join("{:.1f},{:.1f}".format(*f(2 * pi * i / n)) for i in range(n))
    s = (f'<polygon points="{pts}" fill="none" stroke="{BLUE}" stroke-width="{width}" '
         'stroke-opacity="0.45"/>')
    for t in marks:
        (xa, ya), (xb, yb) = f(t - 0.02), f(t + 0.02)
        d = ((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5
        s += head(xb + 5 * (xb - xa) / d, yb + 5 * (yb - ya) / d, (xb - xa) / d, (yb - ya) / d, INK, 10)
    return s


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- left: stretch, twist, fold ---
o.append(loop(lambda t: (70 + 30 * cos(t), 80 - 30 * sin(t)), 13, (pi / 2, 3 * pi / 2)))
o.append(loop(lambda t: (215 + 62 * cos(t), 80 - 30 * sin(t)), 9, (pi / 2, 3 * pi / 2)))
o.append(loop(lambda t: (215 + 62 * cos(t), 225 - 31 * sin(2 * t)), 9, (0.02, pi + 0.02)))
o.append(loop(lambda t: (70 + (32 + 7 * cos(t)) * cos(2 * t), 225 - (32 + 7 * cos(t)) * sin(2 * t)),
              9, (pi / 4 + 0.05, 3 * pi / 4 + 0.05, 5 * pi / 4 + 0.05, 7 * pi / 4 + 0.05), 90))
for x, y, s in ((70, 140, "1 start: flux Φ"), (215, 140, "2 stretch: thinner"),
                (215, 285, "3 twist"), (70, 285, "4 fold: flux 2Φ")):
    o.append(f'<text x="{x}" y="{y}" text-anchor="middle">{s}</text>')
for x0, y0, x1, y1 in ((112, 80, 142, 80), (215, 152, 215, 180), (145, 225, 118, 225)):
    d = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    o.append(f'<path d="M{x0} {y0}L{x1} {y1}" stroke="{RED}" stroke-width="2"/>'
             + head(x1, y1, (x1 - x0) / d, (y1 - y0) / d, RED, 9))
o.append(f'<path d="M55 170V152" stroke="{RED}" stroke-width="2" stroke-dasharray="3 3"/>'
         + head(55, 147, 0, -1, RED, 9) + f'<text x="66" y="168" fill="{RED}">repeat</text>')
o.append('<text x="145" y="22" text-anchor="middle">stretch, twist, fold</text>')

# --- right: growth rate of the Roberts flow ---
X0, X1, Y0, Y1 = 365, 640, 270, 40
G0, G1 = -0.3, 0.2


def px(rm):
    return X0 + log10(rm / 0.5) / log10(16 / 0.5) * (X1 - X0)


def py(g):
    return Y0 - (g - G0) / (G1 - G0) * (Y0 - Y1)


o.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}M{X0} {py(0):.1f}H{X1}" fill="none" stroke="{INK}"/>')
for g in (-0.3, -0.2, -0.1, 0, 0.1, 0.2):
    lab = f"{g:g}".replace("-", "−")
    o.append(f'<path d="M{X0} {py(g):.1f}h-4" stroke="{INK}"/>'
             f'<text x="{X0 - 8}" y="{py(g) + 4:.1f}" text-anchor="end">{lab}</text>')
for r in (0.5, 1, 2, 4, 8, 16):
    o.append(f'<path d="M{px(r):.1f} {Y0}v4" stroke="{INK}"/>'
             f'<text x="{px(r):.1f}" y="{Y0 + 19}" text-anchor="middle">{r:g}</text>')
RMS = [0.5 * 2 ** (i / 3) for i in range(16)]
for kz, wz, color, style in ((0.25, 1, BLUE, ""), (0.5, 1, RED, ' stroke-dasharray="8 4"'),
                             (0.5, 0, INK, ' stroke-dasharray="2 4"')):
    pts = [(px(r), py(g)) for r in RMS
           if (g := growth(r, kz, 5 if r < 5 else 8, wz)) >= G0]
    o.append('<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
             + f'" fill="none" stroke="{color}" stroke-width="2.2"{style}/>')
o.append(f'<text x="{px(1.05):.1f}" y="{py(0.125):.1f}" fill="{BLUE}">κ = k/4</text>')
o.append(f'<text x="{px(5.6):.1f}" y="{py(0.178):.1f}" fill="{RED}">κ = k/2</text>')
o.append(f'<text x="{X1}" y="{py(-0.16):.1f}" text-anchor="end">κ = k/2, no flow along z</text>')
o.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 42}" text-anchor="middle">magnetic Reynolds number</text>')
o.append(f'<text x="{(X0 + X1) / 2}" y="22" text-anchor="middle">growth rate / kU, Roberts flow</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
