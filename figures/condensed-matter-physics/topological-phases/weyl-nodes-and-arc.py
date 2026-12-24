"""Lattice model of a Weyl semimetal with two nodes at kz a = +-pi/2 (kx = ky = 0).

d = (sin kx, sin ky, cos kx + cos ky + cos kz - 2). Left: direction of the Berry curvature of the
lower band in the plane ky = 0, from the two-band formula
F_c = (1/4) eps_cab d.(d_a d x d_b d)/|d|^3. Right: surface Brillouin zone of the
face normal to x: arc of the edge states at E = 0, and at E = 0.3 with the projected bulk pockets.
Used by content/condensed-matter-physics/topological-phases/weyl-semimetals.md.
Run: python figures/condensed-matter-physics/topological-phases/weyl-nodes-and-arc.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 690, 310
Y0, Y1 = 250, 45


def dvec(k):
    return np.array([np.sin(k[0]), np.sin(k[1]), np.cos(k).sum() - 2])


def curvature(k):
    """Lower band, A = i<u|grad u>; checked against plaquette phases."""
    d = dvec(k)
    j = np.array([[np.cos(k[0]), 0, 0], [0, np.cos(k[1]), 0], list(-np.sin(k))])  # j[i, a] = d_i/dk_a
    f = [d @ np.cross(j[:, (c + 1) % 3], j[:, (c + 2) % 3]) for c in range(3)]
    return np.array(f) / (2 * np.linalg.norm(d)**3)


def main():
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">']
    px = lambda k: 55 + (k + 1) / 2 * 260          # kz a / pi, left panel
    py = lambda k: (Y0 + Y1) / 2 - k / .6 * (Y0 - Y1) / 2  # kx a / pi
    path = ""
    for z in np.linspace(-.94, .94, 17):
        for x in np.linspace(-.54, .54, 10):
            f = curvature(np.array([x, 0, z]) * np.pi)
            v = np.array([f[2], -f[0]]) / np.hypot(f[0], f[2]) * 6
            a, b = np.array([px(z), py(x)]) - v, np.array([px(z), py(x)]) + v
            n = np.array([-v[1], v[0]]) * .4
            p, q = b - v * .7 + n, b - v * .7 - n
            path += f"M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}M{p[0]:.0f} {p[1]:.0f}L{b[0]:.0f} {b[1]:.0f}L{q[0]:.0f} {q[1]:.0f}"
    out.append(f'<path d="{path}" fill="none" stroke="{INK}" stroke-width="1" opacity=".75"/>')
    qx = lambda k: 405 + (k + 1) / 2 * 260
    for f, y in ((px, (Y0 + Y1) / 2), (qx, (Y0 + Y1) / 2)):
        for z, c, s in ((-.5, RED, "+"), (.5, BLUE, "−")):
            out.append(f'<circle cx="{f(z):.1f}" cy="{y}" r="8" fill="{"#fff" if s == "−" else c}" stroke="{c}" stroke-width="2"/>'
                       f'<text x="{f(z):.1f}" y="{y + 4.5}" font-weight="bold" fill="{c if s == "−" else "#fff"}">{s}</text>')
    # right panel
    e = .3
    k = np.linspace(-1, 1, 241) * np.pi
    kz, ky, kx = np.meshgrid(k, np.linspace(-.6, .6, 145) * np.pi, np.linspace(0, .3, 41) * np.pi, indexing="ij")
    emin = np.sqrt(np.sin(kx)**2 + np.sin(ky)**2 + (np.cos(kx) + np.cos(ky) + np.cos(kz) - 2)**2).min(2)
    kyv = ky[0, :, 0]
    for sgn in (-1, 1):
        top = [(z, kyv[emin[i] < e]) for i, z in enumerate(k) if z * sgn > 0 and (emin[i] < e).any()]
        pts = [f"{qx(z / np.pi):.1f},{py(v.max() / np.pi):.1f}" for z, v in top]
        pts += [f"{qx(z / np.pi):.1f},{py(v.min() / np.pi):.1f}" for z, v in top[::-1]]
        out.append(f'<polygon points="{" ".join(pts)}" fill="{GREEN}" fill-opacity=".3" stroke="{GREEN}"/>')
    ya = np.arcsin(e)
    zmax = np.arccos(1 - np.cos(ya))  # edge state needs cos ky + cos kz > 1
    out.append(f'<path d="M{qx(-.5) + 9:.1f} {py(0):.1f}H{qx(.5) - 9:.1f}" stroke="{INK}" stroke-width="2.6"/>')
    out.append(f'<path d="M{qx(-zmax / np.pi):.1f} {py(ya / np.pi):.1f}H{qx(zmax / np.pi):.1f}" stroke="{GREEN}" '
               f'stroke-width="2.4" stroke-dasharray="7 4"/>')
    out.append(f'<text x="{qx(0)}" y="{py(0) + 18:.1f}">arc at E = 0</text>'
               f'<text x="{qx(0)}" y="{py(ya / np.pi) - 8:.1f}" fill="{GREEN}">arc at E = 0.3 ε</text>')
    for f, x0, t, lab in ((px, 55, "Berry curvature of the lower band", "x"), (qx, 405, "face normal to x", "y")):
        out.append(f'<path d="M{x0} {Y1}V{Y0}h260" fill="none" stroke="{INK}"/><text x="{f(0)}" y="25">{t}</text>')
        for v, s in ((-1, "−π"), (-.5, "−π/2"), (0, "0"), (.5, "π/2"), (1, "π")):
            out.append(f'<path d="M{f(v):.1f} {Y0}v4" stroke="{INK}"/><text x="{f(v):.1f}" y="{Y0 + 18}">{s}</text>')
            if abs(v) < .6:
                out.append(f'<path d="M{x0} {py(v):.1f}h-4" stroke="{INK}"/><text x="{x0 - 7}" y="{py(v) + 4:.1f}" text-anchor="end">{s}</text>')
        out.append(f'<text x="{f(0)}" y="{Y0 + 40}">k<tspan font-size="9" dy="3">z</tspan><tspan dy="-3"> a</tspan></text>'
                   f'<text transform="translate({x0 - 42} {(Y0 + Y1) / 2}) rotate(-90)">k<tspan font-size="9" dy="3">{lab}</tspan><tspan dy="-3"> a</tspan></text>')
    out.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
