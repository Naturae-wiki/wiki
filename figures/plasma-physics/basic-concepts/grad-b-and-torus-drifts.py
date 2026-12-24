"""Guiding-centre drifts in a non-uniform magnetic field.

Left: numerically integrated orbits of an ion and an electron in a field that points out of the
page and grows upwards, B = 1 + EPS*y about each guiding centre. Both have the same energy; the
mass ratio is 2.25, not 1836, so that both orbits can be seen. They drift in opposite directions.
Right: cross-section of a torus with a purely toroidal field (into the page). The combined
gradient and curvature drift separates the charges, and E x B then pushes the plasma outwards.
Used by content/plasma-physics/basic-concepts/guiding-center-drifts.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 350
EPS = 0.25        # relative change of B over one ion Larmor radius
T_END = 8 * pi    # four ion turns
SCALE = 42        # pixels per ion Larmor radius


def rhs(s, q, m):
    x, y, vx, vy = s
    b = 1 + EPS * y
    return vx, vy, q / m * vy * b, -q / m * vx * b


def orbit(q, m, per_turn):
    """Runge-Kutta orbit starting at the bottom of the loop, with kinetic energy 1/2."""
    v = m ** -0.5
    state = [0.0, -m * v / abs(q), -v if q > 0 else v, 0.0]
    dt = 2 * pi * m / per_turn / 8
    out = [state[:2]]
    for i in range(1, round(T_END / dt) + 1):
        k1 = rhs(state, q, m)
        k2 = rhs([a + dt / 2 * b for a, b in zip(state, k1)], q, m)
        k3 = rhs([a + dt / 2 * b for a, b in zip(state, k2)], q, m)
        k4 = rhs([a + dt * b for a, b in zip(state, k3)], q, m)
        state = [a + dt / 6 * (p + 2 * r + 2 * s + t)
                 for a, p, r, s, t in zip(state, k1, k2, k3, k4)]
        if i % 8 == 0:
            out.append(state[:2])
    return out


def head(x, y, dx, dy, color, size=8):
    """Filled arrowhead with its tip at (x, y), pointing along the unit vector (dx, dy)."""
    bx, by = x - size * dx, y - size * dy
    return (f'<path d="M{x:.1f} {y:.1f}L{bx - size / 2 * dy:.1f} {by + size / 2 * dx:.1f}'
            f'L{bx + size / 2 * dy:.1f} {by - size / 2 * dx:.1f}z" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color, width=2.4):
    d = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    return (f'<path d="M{x0} {y0}L{x1 - 6 * ux:.1f} {y1 - 6 * uy:.1f}" stroke="{color}" '
            f'stroke-width="{width}"/>' + head(x1, y1, ux, uy, color, 10))


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- left: orbits ---
o.append('<text x="190" y="20" text-anchor="middle">B out of the page, stronger upwards</text>')
y, gap = 40.0, 10.0
while y < 335:                        # field points, denser where B is stronger
    n = int(270 / gap)
    o.append(f'<path d="M58 {y:.0f}H{58 + n * gap:.0f}" stroke="{INK}" stroke-opacity="0.45" '
             f'stroke-width="2" stroke-linecap="round" stroke-dasharray="0 {gap:.1f}"/>')
    y += gap
    gap *= 1.11
o.append(arrow(30, 300, 30, 60, INK, 1.8))
o.append('<text transform="translate(20 180) rotate(-90)" text-anchor="middle">gradient of B</text>')
for q, m, color, xs, yc, name in ((1, 1.0, RED, 262, 110, "ion"),
                                  (-1, 1 / 2.25, BLUE, 118, 258, "electron")):
    pts = orbit(q, m, 26)
    xy = [(xs + SCALE * a, yc - SCALE * b) for a, b in pts]
    o.append('<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in xy)
             + f'" fill="none" stroke="{color}" stroke-width="1.8"/>')
    (xa, ya), (xb, yb) = xy[2], xy[4]
    d = ((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5
    o.append(head(xb, yb, (xb - xa) / d, (yb - ya) / d, color, 10))
    drift = xy[-1][0] - xy[0][0]
    side = 1 if drift > 0 else -1
    ye = yc + (62 if q > 0 else 48)
    xm = xs + drift / 2
    o.append(f'<rect x="{xm - 88:.0f}" y="{ye - 9}" width="176" height="27" fill="#fbf8f2" '
             'fill-opacity="0.9"/>')
    o.append(arrow(round(xm - side * 75), ye, round(xm + side * 75), ye, color))
    o.append(f'<text x="{xm:.0f}" y="{ye + 16}" text-anchor="middle" fill="{color}">'
             f'{name} drift</text>')
# --- right: torus cross-section ---
CX, CY, R = 540, 180, 78
o.append(f'<path d="M392 45V320" stroke="{INK}" stroke-dasharray="10 4 2 4"/>')
o.append('<text x="392" y="36" text-anchor="middle">axis</text>')
o.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="{INK}" fill-opacity="0.06" stroke="{INK}" '
         'stroke-width="1.5"/>')
o.append(f'<circle cx="478" cy="60" r="8" fill="none" stroke="{INK}"/>'
         f'<path d="M472.5 54.5l11 11m0 -11l-11 11" stroke="{INK}"/>')
o.append('<text x="492" y="65">B into the page</text>')
for i in range(5):
    x = CX - 40 + 20 * i
    o.append(f'<text x="{x}" y="{CY - 48}" text-anchor="middle" font-size="17" fill="{RED}">+</text>')
    o.append(f'<text x="{x}" y="{CY + 58}" text-anchor="middle" font-size="17" fill="{BLUE}">−</text>')
o.append(arrow(495, 176, 495, 140, RED) + arrow(495, 186, 495, 222, BLUE))
o.append(f'<text x="502" y="164" fill="{RED}">ions</text>'
         f'<text x="502" y="208" fill="{BLUE}">electrons</text>')
o.append(arrow(580, 138, 580, 222, INK, 2) + '<text x="588" y="160">E</text>')
o.append(arrow(585, 180, 645, 180, GREEN, 3))
o.append(f'<text x="655" y="285" text-anchor="end" fill="{GREEN}">E × B pushes the plasma out</text>')
o.append(f'<path d="M628 272L632 190" stroke="{GREEN}" stroke-width="0.9"/>')
o.append(arrow(396, 305, 460, 305, INK, 1.5) + '<text x="428" y="323" text-anchor="middle">R</text>')
o.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
if __name__ == "__main__":  # check of the drift speed against mu*grad(B)/(qB) = EPS/2
    for q, m in ((1, 1.0), (-1, 1 / 2.25)):
        print(q, (orbit(q, m, 40)[-1][0]) / T_END, "first order:", -q * EPS / 2)
