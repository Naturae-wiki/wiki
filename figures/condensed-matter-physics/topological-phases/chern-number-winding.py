"""Chern number of a two-band square-lattice model, d = (sin kx, sin ky, m + cos kx + cos ky).

Left: Berry phase of the lower band around the loop kx = 0..2 pi at fixed ky, from products of
overlaps, for m = -1 (C = 1) and m = -3 (C = 0). Right: band gap against m, with the Chern number
of the lower band in each interval, from the plaquette method on a 12 x 12 grid.
Used by content/condensed-matter-physics/topological-phases/chern-number.md.
Run: python figures/condensed-matter-physics/topological-phases/chern-number-winding.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 680, 300
Y0, Y1 = 245, 35


def lower(kx, ky, m):
    dx, dy, dz = np.sin(kx), np.sin(ky), m + np.cos(kx) + np.cos(ky)
    return np.linalg.eigh(np.array([[dz, dx - 1j * dy], [dx + 1j * dy, -dz]]))[1][:, 0]


def loop_phase(ky, m, n=60):
    u = [lower(2 * np.pi * i / n, ky, m) for i in range(n)]
    return -np.angle(np.prod([np.vdot(u[i], u[(i + 1) % n]) for i in range(n)]))


def chern(m, n=12):
    k = 2 * np.pi * np.arange(n) / n
    u = [[lower(x, y, m) for y in k] for x in k]
    total = 0
    for i in range(n):
        for j in range(n):
            c = [u[i][j], u[(i + 1) % n][j], u[(i + 1) % n][(j + 1) % n], u[i][(j + 1) % n]]
            total -= np.angle(np.prod([np.vdot(c[a], c[(a + 1) % 4]) for a in range(4)]))
    return round(total / (2 * np.pi))


def gap(m):
    return 2 * min(abs(m + 2), abs(m), abs(m - 2)) if abs(m) > 2 else fine_gap(m)


GRID = np.linspace(0, np.pi, 61)


def fine_gap(m):
    x, y = np.meshgrid(GRID, GRID)
    return 2 * np.sqrt((np.sin(x)**2 + np.sin(y)**2 + (m + np.cos(x) + np.cos(y))**2).min())


def px(k):
    return 60 + (k + 1) / 2 * 250          # k in units of pi


def py(g):
    return (Y0 + Y1) / 2 - g / 1.1 * (Y0 - Y1) / 2


def qx(m):
    return 400 + (m + 4) / 8 * 265


def qy(g):
    return Y0 - g / 4.4 * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">',
       f'<path d="M60 {Y1}V{Y0}H310M400 {Y1}V{Y0}H665" fill="none" stroke="{INK}"/>']
names = {-1: "−π", -.5: "−π/2", 0: "0", .5: "π/2", 1: "π"}
for v, s in names.items():
    out.append(f'<path d="M{px(v):.1f} {Y0}v4M60 {py(v):.1f}h-4" stroke="{INK}"/>'
               f'<text x="{px(v):.1f}" y="{Y0 + 18}">{s}</text>'
               f'<text x="53" y="{py(v) + 4:.1f}" text-anchor="end">{s}</text>')
for v in (-1, 1):
    out.append(f'<path d="M60 {py(v):.1f}H310" stroke="{INK}" stroke-dasharray="1 4"/>')
ks = np.linspace(-1, 1, 49)
for part in (ks[ks < -1e-9], ks[ks > 1e-9]):
    pts = " ".join(f"{px(k):.1f},{py(loop_phase(k * np.pi, -1) / np.pi):.1f}" for k in part)
    out.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2.2"/>')
pts = " ".join(f"{px(k):.1f},{py(loop_phase(k * np.pi, -3) / np.pi):.1f}" for k in ks)
out.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2.2" stroke-dasharray="6 4"/>')
for v in (-1, 1):
    out.append(f'<circle cx="{px(0):.1f}" cy="{py(v):.1f}" r="4" fill="#fff" stroke="{RED}" stroke-width="1.8"/>')
out.append(f'<path d="M240 82h24" stroke="{RED}" stroke-width="2.2"/><text x="269" y="86" text-anchor="start">m = −1</text>'
           f'<path d="M240 102h24" stroke="{BLUE}" stroke-width="2.2" stroke-dasharray="6 4"/>'
           f'<text x="269" y="106" text-anchor="start">m = −3</text>')
out.append(f'<text x="{px(0)}" y="{Y0 + 40}">k a</text>'
           f'<text x="{px(0) - 1}" y="{Y0 + 44}" font-size="9">y</text>')
out.append(f'<text transform="translate(14 {(Y0 + Y1) / 2}) rotate(-90)">Berry phase of the loop</text>')

pts = " ".join(f"{qx(m):.1f},{qy(gap(m)):.1f}" for m in np.linspace(-4, 4, 81))
out.append(f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="2.2"/>')
for m in range(-4, 5, 2):
    out.append(f'<path d="M{qx(m):.1f} {Y0}v4" stroke="{INK}"/><text x="{qx(m):.1f}" y="{Y0 + 18}">{str(m).replace("-", "−")}</text>')
for g in range(5):
    out.append(f'<path d="M400 {qy(g):.1f}h-4" stroke="{INK}"/><text x="392" y="{qy(g) + 4:.1f}" text-anchor="end">{g}</text>')
for m in (-3, -1, 1, 3):
    c = chern(m)
    label = f"C = {c}".replace("-", "−")
    out.append(f'<text x="{qx(m * .98):.1f}" y="{qy(3.85):.1f}" font-size="13" fill="{RED if c else BLUE}">{label}</text>')
for m in (-2, 0, 2):
    out.append(f'<path d="M{qx(m):.1f} {Y1}V{Y0}" stroke="{INK}" stroke-dasharray="1 4"/>')
out.append(f'<text x="{qx(0):.1f}" y="{Y0 + 40}">mass parameter m</text>')
out.append(f'<text transform="translate(366 {(Y0 + Y1) / 2}) rotate(-90)">band gap / ε</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
