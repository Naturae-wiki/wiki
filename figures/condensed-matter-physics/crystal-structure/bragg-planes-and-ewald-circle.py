"""The same diffraction condition in real space (Bragg) and in reciprocal space (Laue).

Left: two rays reflected by neighbouring lattice planes at distance d; the thick segments are the
extra path 2 d sin(theta). Right: Ewald construction in a square reciprocal lattice. The circle of
radius |k| is centred so that k ends on the origin O; it passes through the lattice point G, so
k' = k + G has the same length. The dotted line, the bisector of OG, is parallel to the planes.
Used by content/condensed-matter-physics/crystal-structure/bragg-and-laue-diffraction.md.

Run: python figures/condensed-matter-physics/crystal-structure/bragg-planes-and-ewald-circle.py
"""
from math import asin, atan2, cos, hypot, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 700, 330


def arrow(x, y, u, v, color, width=2, dash=""):
    n = hypot(u - x, v - y)
    ex, ey = (u - x) / n, (v - y) / n
    bx, by = u - 9 * ex, v - 9 * ey
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x:.1f} {y:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="{width}"{d}/>'
            f'<polygon points="{u:.1f},{v:.1f} {bx - 4 * ey:.1f},{by + 4 * ex:.1f} '
            f'{bx + 4 * ey:.1f},{by - 4 * ex:.1f}" fill="{color}"/>')


def text(x, y, s, color=INK, anchor="start", size=13):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}">',
       text(165, 18, "real space: Bragg", anchor="middle"),
       text(520, 18, "reciprocal space: Laue", anchor="middle")]

# --- Left: planes and rays ---
TH = 32 * pi / 180
d, xa, y1 = 88, 165, 150
c, s = cos(TH), sin(TH)
for k in range(2):
    y = y1 + k * d
    out.append(f'<path d="M20 {y:.1f}H310" stroke="{INK}" stroke-width="0.8"/>')
    out.append("".join(f'<circle cx="{xa + j * 58}" cy="{y:.1f}" r="4"/>' for j in range(-2, 3)))
for k in range(2):
    y = y1 + k * d
    L = 150 + k * 10
    stop = k * d * s                # the lower arrow ends where the thick segment starts
    out.append(arrow(xa - L * c, y - L * s, xa - stop * c, y - stop * s, BLUE, 1.6))
    L = 150 - k * 15                # keeps the lower ray clear of the arrow for d
    out.append(arrow(xa, y, xa + L * c, y - L * s, BLUE, 1.6))
yb = y1 + d
seg = d * s
# feet of the perpendiculars from the upper atom to the lower ray
fx, fy = seg * c, seg * s
out.append(f'<path d="M{xa} {y1}L{xa - fx:.1f} {yb - fy:.1f}M{xa} {y1}L{xa + fx:.1f} {yb - fy:.1f}" '
           f'stroke="{INK}" stroke-dasharray="3 3"/>')
out.append(f'<path d="M{xa - fx:.1f} {yb - fy:.1f}L{xa} {yb}L{xa + fx:.1f} {yb - fy:.1f}" '
           f'stroke="{RED}" stroke-width="5" fill="none"/>')
out.append(text(xa, yb + 24, f'thick: extra path 2d sin θ', RED, "middle"))
r = 40
out.append(f'<path d="M{xa - r} {y1}A{r} {r} 0 0 1 {xa - r * c:.1f} {y1 - r * s:.1f}M{xa + r} {y1}'
           f'A{r} {r} 0 0 0 {xa + r * c:.1f} {y1 - r * s:.1f}" stroke="{INK}" fill="none"/>')
out.append(text(xa - 54, y1 - 10, "θ", anchor="middle"))
out.append(text(xa + 54, y1 - 10, "θ", anchor="middle"))
out.append(f'<path d="M298 {y1 + 4}V{yb - 4}M295 {y1 + 11}l3 -7l3 7M295 {yb - 11}l3 7l3 -7" '
           f'stroke="{INK}" fill="none"/>')
out.append(text(306, (y1 + yb) / 2 + 4, "d"))

# --- Right: Ewald circle ---
g = 44                              # pixels per reciprocal lattice constant
ox, oy = 520, 236                   # origin O of the reciprocal lattice
P = (1, 2)                          # the lattice point on the circle, in units of 2 pi / a
R = 2.34                            # chosen so that no other lattice point is close to the circle
half = hypot(*P) / 2
t = -sqrt(R * R - half * half)      # centre on the bisector of OP, on the left
n = hypot(*P)
cx = P[0] / 2 + t * P[1] / n
cy = P[1] / 2 - t * P[0] / n
theta = asin(half / R)
for i in range(-4, 5):
    for j in range(-2, 5):
        x, y = ox + g * i, oy - g * j
        if 352 < x < 692 and 30 < y < 326:
            out.append(f'<circle cx="{x}" cy="{y}" r="2.6"/>')
X, Y = ox + g * cx, oy - g * cy
gx, gy = ox + g * P[0], oy - g * P[1]
out.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{R * g:.1f}" fill="none" stroke="{INK}"/>')
bx, by = P[1] / n, -P[0] / n
out.append(f'<path d="M{X - 40 * bx:.1f} {Y + 40 * by:.1f}L{X + 200 * bx:.1f} {Y - 200 * by:.1f}" '
           f'stroke="{INK}" stroke-dasharray="2 4"/>')
out.append(arrow(X, Y, ox, oy, BLUE))
out.append(arrow(X, Y, gx, gy, BLUE))
out.append(arrow(ox, oy, gx, gy, RED, 2, "6 3"))
b = '<tspan font-weight="bold">{}</tspan>'
out.append(text(ox + 8, oy + 16, "O"))
out.append(text(gx + 8, gy - 6, b.format("G"), RED))
mx, my = (X + ox) / 2, (Y + oy) / 2
out.append(text(mx - 24, my + 14, b.format("k"), BLUE))
mx, my = (X + gx) / 2, (Y + gy) / 2
out.append(text(mx - 14, my - 8, b.format("k") + "′", BLUE))
a0 = atan2(-by, bx)                 # screen angles (y down)
for sg in (1, -1):
    ang = a0 + sg * theta / 2
    out.append(text(X + 34 * cos(ang), Y + 34 * sin(ang) + 4, "θ", anchor="middle", size=12))
rr = 24
p1 = (X + rr * cos(a0 - theta), Y + rr * sin(a0 - theta))
p2 = (X + rr * cos(a0 + theta), Y + rr * sin(a0 + theta))
out.append(f'<path d="M{p1[0]:.1f} {p1[1]:.1f}A{rr} {rr} 0 0 1 {p2[0]:.1f} {p2[1]:.1f}" stroke="{INK}" fill="none"/>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
