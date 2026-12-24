"""Opening of the Mott gap.

Left: energies at which an electron can be removed from or added to a half-filled lattice, in the
rough estimate of two bands of width W centred at 0 and U; they separate at U = W.
Right: exact charge gap of the half-filled Hubbard chain (Lieb-Wu, Ovchinnikov integral)
compared with the estimate U - W = U - 4t.
Used by content/condensed-matter-physics/many-body-physics/mott-insulators.md.

Writes a small hand-built SVG next to this script. Needs scipy.
Run: python figures/condensed-matter-physics/many-body-physics/mott-gap.py
"""
from math import pi, sinh, sqrt
from pathlib import Path

from scipy.integrate import quad

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 320
Y0, Y1 = 268, 30


def gap(u):
    """Gap over t of the half-filled chain."""
    if u < .3:
        return 0.0
    g = lambda y: sqrt(y * y - 1) / sinh(2 * pi * y / u)
    return 16 / u * quad(g, 1, 1 + 6 * u, limit=500)[0]


def px(u):
    return 56 + u / 2.5 * 250


def py(e):
    return Y0 - (e + .75) / 4 * (Y0 - Y1)


def qx(u):
    return 400 + u / 10 * 260


def qy(e):
    return Y0 - e / 7 * (Y0 - Y1)


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def poly(pts):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)


up = [(px(0), py(-.5)), (px(2.5), py(2)), (px(2.5), py(3)), (px(0), py(.5))]
low = [(px(0), py(-.5)), (px(2.5), py(-.5)), (px(2.5), py(.5)), (px(0), py(.5))]
o.append(f'<polygon points="{poly(low)}" fill="{BLUE}" fill-opacity=".28" stroke="{BLUE}" stroke-width="1.6"/>')
o.append(f'<polygon points="{poly(up)}" fill="{RED}" fill-opacity=".18" stroke="{RED}" stroke-width="1.6" stroke-dasharray="6 3"/>')
o.append(f'<g fill="none" stroke="{INK}">')
t = "".join(f"M{px(u):.1f} {Y0}v4" for u in (0, .5, 1, 1.5, 2, 2.5))
t += "".join(f"M56 {py(e):.1f}h-4" for e in (0, 1, 2, 3))
o.append(f'<path d="M56 {Y1}V{Y0}H{px(2.5):.1f}{t}"/>')
o.append(f'<path d="M{px(1):.1f} {Y1 + 12}V{Y0}" stroke-dasharray="2 4"/>')
o.append(f'<path d="M{px(0):.1f} {py(0):.1f}L{px(2.5):.1f} {py(1.25):.1f}" stroke-dasharray="8 3 2 3"/>')
x = px(2.2)
o.append(f'<path d="M{x:.1f} {py(.5):.1f}V{py(1.7):.1f}m-3 6l3 -6l3 6M{x - 3:.1f} {py(.5) - 6:.1f}l3 6l3 -6"/>')
t = "".join(f"M{qx(u):.1f} {Y0}v4" for u in range(0, 11, 2)) + "".join(f"M400 {qy(e):.1f}h-4" for e in range(0, 8))
o.append(f'<path d="M400 {Y1}V{Y0}H{qx(10):.1f}{t}"/>')
o.append(f'<path d="M{qx(4):.1f} {qy(0):.1f}L{qx(10):.1f} {qy(6):.1f}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"/>')
o.append(f'<polyline points="{poly([(qx(i / 5), qy(gap(i / 5))) for i in range(51)])}" stroke="{RED}" stroke-width="2"/>')
o.append("</g>")
o.append('<g text-anchor="middle">')
for u in (0, .5, 1, 1.5, 2, 2.5):
    o.append(f'<text x="{px(u):.1f}" y="{Y0 + 17}">{u:g}</text>')
for u in range(0, 11, 2):
    o.append(f'<text x="{qx(u):.1f}" y="{Y0 + 17}">{u}</text>')
o.append(f'<text x="{px(1.25):.1f}" y="{Y0 + 38}">repulsion U / W</text>')
o.append(f'<text x="{qx(5):.1f}" y="{Y0 + 38}">repulsion U / t</text>')
m = (Y0 + Y1) // 2
o.append(f'<text transform="translate(24 {m}) rotate(-90)">energy / W</text>')
o.append(f'<text transform="translate(372 {m}) rotate(-90)">gap / t</text>')
o.append(f'<text x="{px(.5):.1f}" y="{Y1 + 4}">metal</text><text x="{px(1.65):.1f}" y="{Y1 + 4}">insulator</text>')
o.append(f'<text x="{qx(5):.1f}" y="18">half-filled chain</text></g>')
o.append('<g text-anchor="end">')
for e in (0, 1, 2, 3):
    o.append(f'<text x="49" y="{py(e) + 4:.1f}">{e}</text>')
for e in range(0, 8):
    o.append(f'<text x="393" y="{qy(e) + 4:.1f}">{e}</text>')
o.append("</g>")
o.append(f'<text x="{px(1.45):.1f}" y="{py(-.08):.1f}" fill="{BLUE}">removal</text>')
o.append(f'<text transform="translate({px(1.5):.1f} {py(1.4):.1f}) rotate(-31)" fill="{RED}">addition</text>')
o.append(f'<text x="{x + 5:.1f}" y="{py(.72):.1f}">gap</text>')
o.append(f'<text x="{qx(6.8):.1f}" y="{qy(2.3):.1f}" fill="{BLUE}">U − 4t</text>')
o.append(f'<text x="{qx(5.6):.1f}" y="{qy(3.7):.1f}" fill="{RED}" text-anchor="end">exact</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
