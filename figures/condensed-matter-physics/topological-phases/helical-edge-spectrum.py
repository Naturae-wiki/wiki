"""Spectrum of a wide strip of a two-dimensional insulator with time reversal symmetry.

Two copies of the lattice model of the Chern-number page: spin up has h(k), spin down h*(-k).
Shaded: all energies +-|d(kx, ky)| of the bulk at a given ky. Lines: edge states +-sin(ky a) of the
left edge, which exist where |m + cos(ky a)| < 1. Right: directions of motion in real space.
Used by content/condensed-matter-physics/topological-phases/topological-insulators.md.
Run: python figures/condensed-matter-physics/topological-phases/helical-edge-spectrum.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 700, 300
Y0, Y1, EMAX = 245, 40, 2.0
KX = np.linspace(0, np.pi, 181)


def bulk(ky, m):
    e = np.sqrt(np.sin(KX)**2 + np.sin(ky)**2 + (m + np.cos(KX) + np.cos(ky))**2)
    return min(e.min(), EMAX), min(e.max(), EMAX)


def py(e):
    return (Y0 + Y1) / 2 - e / EMAX * (Y0 - Y1) / 2


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">']
KY = np.linspace(-1, 1, 61)
for x0, m, title in ((52, -1, "m = −1: one pair of edge states"), (290, -3, "m = −3: no edge states")):
    def px(k):
        return x0 + (k + 1) / 2 * 200
    lo, hi = zip(*(bulk(k * np.pi, m) for k in KY))
    for s in (1, -1):
        pts = [f"{px(k):.1f},{py(s * e):.1f}" for k, e in zip(KY, lo)]
        pts += [f"{px(k):.1f},{py(s * e):.1f}" for k, e in zip(KY[::-1], hi[::-1])]
        out.append(f'<polygon points="{" ".join(pts)}" fill="#d9d4cb" stroke="none"/>')
    if m == -1:
        ks = KY[abs(m + np.cos(KY * np.pi)) < 1]
        ks = np.concatenate([[-.5], ks[abs(ks) < .5], [.5]])
        for s, col, dash in ((1, RED, ""), (-1, BLUE, ' stroke-dasharray="6 4"')):
            pts = " ".join(f"{px(k):.1f},{py(s * np.sin(k * np.pi)):.1f}" for k in ks)
            out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.4"{dash}/>')
        out.append(f'<text x="{px(.2)}" y="{py(.23):.1f}" fill="{RED}" text-anchor="start">spin ↑</text>'
                   f'<text x="{px(.2)}" y="{py(-.33):.1f}" fill="{BLUE}" text-anchor="start">spin ↓</text>')
    out.append(f'<path d="M{x0} {Y1}V{Y0}h200" fill="none" stroke="{INK}"/>')
    for v, s in ((-1, "−π"), (0, "0"), (1, "π")):
        out.append(f'<path d="M{px(v):.1f} {Y0}v4" stroke="{INK}"/><text x="{px(v):.1f}" y="{Y0 + 18}">{s}</text>')
    for v in (-2, -1, 0, 1, 2):
        out.append(f'<path d="M{x0} {py(v):.1f}h-4" stroke="{INK}"/>'
                   f'<text x="{x0 - 7}" y="{py(v) + 4:.1f}" text-anchor="end">{str(v).replace("-", "−")}</text>')
    out.append(f'<text x="{px(0)}" y="24">{title}</text>'
               f'<text x="{px(0)}" y="{Y0 + 40}">k<tspan font-size="9" dy="3">y</tspan><tspan dy="-3"> a</tspan></text>')
out.append(f'<text transform="translate(14 {(Y0 + Y1) / 2}) rotate(-90)">energy / ε</text>')
out.append(f'<rect x="545" y="{Y1}" width="110" height="{Y0 - Y1}" fill="#d9d4cb" stroke="{INK}"/>'
           f'<text x="600" y="24">edges of the strip</text><text x="600" y="138">insulating</text>'
           f'<text x="600" y="154">bulk</text>')


def arrow(x, up, col, dash, label, lx):
    a, b = (225, 65) if up else (65, 225)
    t = 9 if up else -9
    return (f'<path d="M{x} {a}V{b}" stroke="{col}" stroke-width="2.4"{dash}/>'
            f'<path d="M{x - 5} {b + t}L{x} {b}l5 {t}" fill="none" stroke="{col}" stroke-width="2.4"/>'
            f'<text x="{lx}" y="149" font-size="15" fill="{col}">{label}</text>')


D = ' stroke-dasharray="6 4"'
out += [arrow(537, True, RED, "", "↑", 526), arrow(553, False, BLUE, D, "↓", 565),
        arrow(647, True, BLUE, D, "↓", 636), arrow(663, False, RED, "", "↑", 675)]
out.append(f'<path d="M500 280h26m-5 -4l5 4l-5 4M500 280v-26m-4 5l4 -5l4 5" fill="none" stroke="{INK}"/>'
           f'<text x="535" y="284">x</text><text x="500" y="249">y</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
