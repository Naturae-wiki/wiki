"""Magnetic reconnection: geometry of a current layer and the speed of reconnection.

Left: field lines traced numerically in the exact field of a thin current sheet lying on
-1 < x < 1, y = 0 (Bx - i By = -i sqrt(z^2 - 1), z = x + i y). The grey box is the resistive layer,
its thickness exaggerated. Right: inflow speed over Alfven speed against the Lundquist number S:
Sweet-Parker S^(-1/2), Petschek's upper estimate pi/(8 ln S), and the levels quoted from
simulations with plasmoids (0.01, above S of about 1e4) and without collisions (0.1).
Used by content/plasma-physics/magnetohydrodynamics/magnetic-reconnection.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from cmath import sqrt as csqrt
from math import hypot, log, log10, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 320
CX, CY, SC = 165, 165, 76      # left panel: centre and pixels per unit length
XM, YM = 1.95, 1.45            # half-size of the left panel


def field(x, y):
    z = complex(x, y)
    w = -1j * csqrt(z - 1) * csqrt(z + 1)   # branch cut only on -1 < x < 1
    return w.real, -w.imag


def trace(x, y, sign, step=0.02):
    """Field line from (x, y) until it leaves the panel (midpoint rule)."""
    pts = [(x, y)]
    while abs(x) <= XM and abs(y) <= YM and len(pts) < 600:
        bx, by = field(x, y)
        b = hypot(bx, by)
        xm, ym = x + sign * step / 2 * bx / b, y + sign * step / 2 * by / b
        bx, by = field(xm, ym)
        b = hypot(bx, by)
        x, y = x + sign * step * bx / b, y + sign * step * by / b
        pts.append((x, y))
    return pts[:-1]


def head(x, y, dx, dy, color, size=8):
    """Filled arrowhead with its tip at (x, y), pointing along the unit vector (dx, dy)."""
    bx, by = x - size * dx, y - size * dy
    return (f'<path d="M{x:.1f} {y:.1f}L{bx - size / 2 * dy:.1f} {by + size / 2 * dx:.1f}'
            f'L{bx + size / 2 * dy:.1f} {by - size / 2 * dx:.1f}z" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color, width=3):
    d = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    return (f'<path d="M{x0} {y0}L{x1 - 8 * ux:.1f} {y1 - 8 * uy:.1f}" stroke="{color}" '
            f'stroke-width="{width}"/>' + head(x1, y1, ux, uy, color, 11))


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- left panel ---
o.append(f'<rect x="{CX - SC}" y="{CY - 7}" width="{2 * SC}" height="14" fill="{INK}" '
         f'fill-opacity="0.25" stroke="{INK}" stroke-width="0.8"/>')
starts = [(0, s * y) for y in (0.17, 0.5, 0.83, 1.16) for s in (1, -1)]
starts += [(s * x, 0) for x in (1.3, 1.53, 1.74) for s in (1, -1)]
for x, y in starts:
    line = trace(x, y, -1)[::-1] + trace(x, y, 1)[1:]
    pix = [(CX + SC * a, CY - SC * b) for a, b in line]
    o.append('<polyline points="' + " ".join(f"{a:.0f},{b:.0f}" for a, b in pix[::9] + pix[-1:])
             + f'" fill="none" stroke="{BLUE}" stroke-width="1.5"/>')
    i = len(pix) // 2 + (22 if x == 0 else 14)
    (xa, ya), (xb, yb) = pix[i - 2], pix[i]
    d = hypot(xb - xa, yb - ya)
    o.append(head(xb, yb, (xb - xa) / d, (yb - ya) / d, BLUE, 9))
o.append(arrow(CX, 62, CX, 108, RED) + arrow(CX, 268, CX, 222, RED))
o.append(arrow(CX + 84, CY, CX + 140, CY, GREEN) + arrow(CX - 84, CY, CX - 140, CY, GREEN))
BG = 'fill="#fbf8f2" fill-opacity="0.92"'
o.append(f'<rect x="{CX + 8}" y="72" width="48" height="19" {BG}/>'
         f'<text x="{CX + 12}" y="87" fill="{RED}">inflow</text>')
o.append(f'<rect x="{CX + 86}" y="{CY + 11}" width="56" height="18" {BG}/>'
         f'<text x="{CX + 89}" y="{CY + 25}" fill="{GREEN}">outflow</text>')
o.append(f'<text x="{CX}" y="22" text-anchor="middle">field lines and plasma flow</text>')
o.append(f'<path d="M{CX - SC} 298H{CX + SC}M{CX - SC} 293v10M{CX + SC} 293v10" stroke="{INK}"/>')
o.append(f'<text x="{CX}" y="315" text-anchor="middle">length 2L</text>')

# --- right panel ---
X0, X1, Y0, Y1 = 390, 645, 262, 36


def px(ls):
    return X0 + (ls - 2) / 12 * (X1 - X0)



o.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
UP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
for k in range(2, 15, 2):
    o.append(f'<path d="M{px(k):.1f} {Y0}v4" stroke="{INK}"/><text x="{px(k):.1f}" y="{Y0 + 19}" '
             f'text-anchor="middle">10{str(k).translate(UP)}</text>')
for k in range(0, -8, -1):
    y = Y1 - k / 7.5 * (Y0 - Y1)
    o.append(f'<path d="M{X0} {y:.1f}h-4" stroke="{INK}"/><text x="{X0 - 8}" y="{y + 4:.1f}" '
             f'text-anchor="end">{"1" if k == 0 else "10" + str(k).translate(UP)}</text>')


def ry(r):
    return Y1 - log10(r) / 7.5 * (Y0 - Y1)


o.append(f'<path d="M{px(2):.1f} {ry(.1):.1f}L{px(14):.1f} {ry(1e-7):.1f}" stroke="{RED}" '
         'stroke-width="2.2"/>')
pet = " ".join(f"{px(k / 2):.1f},{ry(pi / 8 / log(10 ** (k / 2))):.1f}" for k in range(6, 29))
o.append(f'<polyline points="{pet}" fill="none" stroke="{GREEN}" stroke-width="2" '
         'stroke-dasharray="8 4"/>')
o.append(f'<path d="M{px(4):.1f} {ry(.0085):.1f}H{X1}" stroke="{BLUE}" stroke-width="2.4" '
         'stroke-dasharray="2 4"/>')
o.append(f'<path d="M{px(2):.1f} {ry(.1):.1f}H{X1}" stroke="{INK}" stroke-width="1.6"/>')
o.append(f'<text x="{X1}" y="{ry(.1) - 7:.1f}" text-anchor="end">collisionless, about 0.1</text>')
o.append(f'<text x="{X1}" y="{ry(.03) + 3:.1f}" text-anchor="end" fill="{GREEN}">Petschek</text>')
o.append(f'<text x="{X1}" y="{ry(.0085) + 17:.1f}" text-anchor="end" fill="{BLUE}">'
         'plasmoids, about 0.01</text>')
o.append(f'<text x="{px(3.1):.1f}" y="{ry(1e-6):.1f}" fill="{RED}">Sweet–Parker</text>')
o.append(f'<path d="M{px(8):.1f} {ry(1e-6) - 9:.1f}L{px(10.1):.1f} {ry(10 ** -5.0):.1f}" '
         f'stroke="{RED}" stroke-width="0.9"/>')
o.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 42}" text-anchor="middle">Lundquist number S</text>')
o.append(f'<text x="{(X0 + X1) / 2}" y="22" text-anchor="middle">inflow speed / Alfvén speed</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
