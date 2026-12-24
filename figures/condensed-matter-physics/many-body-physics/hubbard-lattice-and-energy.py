"""The Hubbard model: the processes on the lattice, and the energy of a half-filled chain.

Left: a square lattice with a hop of amplitude t and a doubly occupied site of cost U.
Right: ground-state energy per site of the half-filled chain against U/t. Exact (Lieb-Wu
integral), one paramagnetic determinant (-4t/pi + U/4) and spin-only limit (-4 ln2 t^2/U).
Used by content/condensed-matter-physics/many-body-physics/hubbard-model.md.

Writes a small hand-built SVG next to this script. Needs scipy for the exact curve.
Run: python figures/condensed-matter-physics/many-body-physics/hubbard-lattice-and-energy.py
"""
from math import exp, log, pi
from pathlib import Path

from scipy.integrate import quad
from scipy.special import j0, j1

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 320
Y0, Y1 = 268, 28


def exact(u):
    """Energy per site over t: -4 int J0 J1 / (x (1 + exp(x u / 2))) dx."""
    if u == 0:
        return -4 / pi
    top = min(80 / u, 400)
    return -4 * quad(lambda x: j0(x) * j1(x) / (x * (1 + exp(x * u / 2))), 0, top, limit=1000)[0]


def qx(u):
    return 392 + u / 12 * 270


def qy(e):
    return Y0 - (e + 1.4) / 1.8 * (Y0 - Y1)


def line(pts, color, dash="", w=2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return ('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
            + f'" stroke="{color}" stroke-width="{w}"{d}/>')


def spin(x, y, up, color):
    s = -1 if up else 1
    return f'<path d="M{x} {y - 13 * s}V{y + 13 * s}m-4 {-6 * s}l4 {6 * s}l4 {-6 * s}" stroke="{color}" stroke-width="2.2"/>'


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<g fill="none" stroke="{INK}">']
X, Y = (50, 125, 200, 275), (70, 150, 230)
o.append('<path d="' + "".join(f"M{x} 40V260" for x in X) + "".join(f"M20 {y}H305" for y in Y)
         + '" stroke-width=".6"/>')
o.append("</g><g>")
for x in X:
    for y in Y:
        o.append(f'<circle cx="{x}" cy="{y}" r="19" fill="white" stroke="{INK}"/>')
o.append('</g><g fill="none">')
# (column, row): spins; one site empty, one doubly occupied
conf = {(0, 0): "u", (1, 0): "d", (2, 0): "u", (3, 0): "d", (0, 1): "d", (1, 1): "", (2, 1): "ud",
        (3, 1): "u", (0, 2): "u", (1, 2): "d", (2, 2): "u", (3, 2): "d"}
for (i, j), s in conf.items():
    if s == "ud":
        o.append(spin(X[i] - 6, Y[j], True, RED))
        o.append(spin(X[i] + 6, Y[j], False, BLUE))
    elif s:
        o.append(spin(X[i], Y[j], s == "u", RED if s == "u" else BLUE))
o.append(f'<path d="M188 131C175 112 150 112 137 131m0 -9v9h9" stroke="{GREEN}" stroke-width="2"/>')
ticks = "".join(f"M{qx(u):.1f} {Y0}v4" for u in range(0, 13, 2))
ticks += "".join(f"M392 {qy(e):.1f}h-4" for e in (-1.2, -.8, -.4, 0, .4))
o.append(f'<path d="M392 {Y1}V{Y0}H{qx(12):.1f}{ticks}" stroke="{INK}"/>')
o.append(f'<path d="M392 {qy(0):.1f}H{qx(12):.1f}" stroke="{INK}" stroke-width=".6"/>')
o.append(line([(qx(0), qy(-4 / pi)), (qx(6.69), qy(-4 / pi + 6.69 / 4))], BLUE, "7 4"))
us = [i / 4 for i in range(49)]
o.append(line([(qx(u), qy(-4 * log(2) / u)) for u in us if u >= 2], GREEN, "2 3"))
o.append(line([(qx(u), qy(exact(u))) for u in us], RED))
o.append("</g>")
o.append('<rect x="154" y="98" width="17" height="16" fill="white"/>')
o.append(f'<text x="162" y="111" text-anchor="middle" fill="{GREEN}">t</text>')
o.append('<rect x="208" y="170" width="17" height="16" fill="white"/>')
o.append(f'<text x="216" y="183" text-anchor="middle">U</text>')
o.append('<g text-anchor="middle">')
for u in range(0, 13, 2):
    o.append(f'<text x="{qx(u):.1f}" y="{Y0 + 17}">{u}</text>')
o.append(f'<text x="{qx(6):.1f}" y="{Y0 + 38}">repulsion U / t</text>')
o.append(f'<text transform="translate(348 {(Y0 + Y1) // 2}) rotate(-90)">energy per site / t</text></g>')
o.append('<g text-anchor="end">')
for e in (-1.2, -.8, -.4, 0, .4):
    o.append(f'<text x="385" y="{qy(e) + 4:.1f}">{str(e).replace("-", "−")}</text>')
o.append("</g>")
o.append(f'<text x="{qx(6.9):.1f}" y="{qy(.27):.1f}" fill="{BLUE}">one determinant,</text>')
o.append(f'<text x="{qx(6.9):.1f}" y="{qy(.27) + 15:.1f}" fill="{BLUE}">no magnetic order</text>')
o.append(f'<text x="{qx(4.6):.1f}" y="{qy(-.8):.1f}" fill="{GREEN}">spins only</text>')
o.append(f'<text x="{qx(8.3):.1f}" y="{qy(-.17):.1f}" fill="{RED}">exact</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
