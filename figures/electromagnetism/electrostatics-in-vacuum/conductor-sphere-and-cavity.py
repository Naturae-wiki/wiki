"""Conductors in equilibrium: a sphere in a uniform field, and a charge in a cavity.

Left: neutral conducting sphere, field E_r = E0 cos(t)(1 + 2R^3/r^3), E_t = -E0 sin(t)(1 - R^3/r^3),
lines integrated numerically; the size of the signs follows the surface density 3 eps0 E0 cos(t).
Right: a point charge off centre in a spherical cavity of a neutral conducting ball. In the cavity
the field is that of the charge and its image; outside it is radial from the centre of the ball.
Used by content/electromagnetism/electrostatics-in-vacuum/conductors-in-electrostatics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electrostatics-in-vacuum/conductor-sphere-and-cavity.py
"""
from math import cos, hypot, pi, radians, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330
OUT = []


def add(s):
    OUT.append(s)


def text(x, y, s, color=INK, anchor="middle"):
    add(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>')


def head(x, y, ux, uy, color=BLUE):
    """Arrowhead centred on (x, y), pointing along (ux, uy) in pixel coordinates."""
    add(f'<polygon points="{x + 5 * ux:.1f},{y + 5 * uy:.1f} {x - 4 * ux - 4 * uy:.1f},{y - 4 * uy + 4 * ux:.1f} '
        f'{x - 4 * ux + 4 * uy:.1f},{y - 4 * uy - 4 * ux:.1f}" fill="{color}"/>')


def poly(pts):
    add(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" '
        f'stroke="{BLUE}" stroke-width="1.5"/>')


def sign(x, y, s, plus, color):
    v = f"M{x:.1f} {y - s:.1f}v{2 * s:.1f}" if plus else ""
    add(f'<path d="M{x - s:.1f} {y:.1f}h{2 * s:.1f}{v}" stroke="{color}" stroke-width="2"/>')


def trace(x, y, field, stop, h=0.01):
    """Runge-Kutta along the direction of field from (x, y) until stop(x, y)."""
    def f(a, b):
        u, v = field(a, b)
        e = hypot(u, v)
        return u / e, v / e
    pts = [(x, y)]
    while not stop(x, y):
        k1 = f(x, y)
        k2 = f(x + h / 2 * k1[0], y + h / 2 * k1[1])
        k3 = f(x + h / 2 * k2[0], y + h / 2 * k2[1])
        k4 = f(x + h * k3[0], y + h * k3[1])
        x += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        y += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        pts.append((x, y))
    return pts


add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
    f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">')

# --- Left: sphere in a uniform field along x (lengths in units of the radius) ---
CX, CY, R, XM = 165, 158, 62, 2.45


def sphere_field(x, y):
    """Uniform field along x plus the dipole field of the induced charge."""
    r = hypot(x, y)
    return 1 + (3 * x * x / r ** 2 - 1) / r ** 3, 3 * x * y / r ** 5


add(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="{INK}" fill-opacity="0.13" stroke="{INK}" stroke-width="2"/>')
for y0 in (0, 0.45, 0.9, 1.35, 1.8, 2.2):
    for s in ((1, -1) if y0 else (1,)):
        pts = trace(-XM, s * y0, sphere_field, lambda x, y: hypot(x, y) < 1.005 or x > 0)
        hit = pts[-1][0] < -0.01
        n = 12 if y0 else len(pts)
        half = pts[::n] + [pts[-1]]
        mirror = [(-x, y) for x, y in reversed(half)]
        for part in ([half, mirror] if hit else [half + mirror]):
            poly([(CX + R * x, CY - R * y) for x, y in part])
        for x, y in (pts[45], (-pts[45][0], pts[45][1])):
            u, v = sphere_field(x, y)
            e = hypot(u, v)
            head(CX + R * x, CY - R * y, u / e, -v / e)
for deg in (0, 22.5, 45, 67.5, 112.5, 135, 157.5, 180):  # as many minus as plus signs: the sphere is neutral
    for t in ((deg,) if deg in (0, 180) else (deg, -deg)):
        c = cos(radians(t))
        if abs(c) > 0.15:
            sign(CX + 0.84 * R * c, CY - 0.84 * R * sin(radians(t)), 1.6 + 3.4 * abs(c), c > 0, RED if c > 0 else BLUE)
text(CX, CY + 5, "E = 0")
text(CX, 322, "sphere in a uniform field")

# --- Right: charge in a cavity of a neutral ball (lengths in units of the cavity radius) ---
QX, QY, RO, RC = 495, 158, 92, 50
S = 0.5                                       # offset of the charge


def cavity_field(x, y):
    """Point charge at (S, 0) and its image -1/S at (1/S, 0), for a grounded unit sphere."""
    d1, d2 = hypot(x - S, y), hypot(x - 1 / S, y)
    q2 = -1 / S
    return ((x - S) / d1 ** 3 + q2 * (x - 1 / S) / d2 ** 3, y / d1 ** 3 + q2 * y / d2 ** 3)


add(f'<circle cx="{QX}" cy="{QY}" r="{(RO + RC) / 2}" fill="none" stroke="{INK}" stroke-opacity="0.13" stroke-width="{RO - RC}"/>')
for r in (RO, RC):
    add(f'<circle cx="{QX}" cy="{QY}" r="{r}" fill="none" stroke="{INK}" stroke-width="2"/>')
for i in range(12):
    a = (i + 0.5) * pi / 6
    pts = trace(S + 0.12 * cos(a), 0.12 * sin(a), cavity_field, lambda x, y: hypot(x, y) > 0.995)
    poly([(QX + RC * x, QY - RC * y) for x, y in pts[::8] + [pts[-1]]])
    x, y = pts[-1]                            # negative charge where the line ends on the wall
    sign(QX + (RC + 9) * x, QY - (RC + 9) * y, 3.5, False, BLUE)
    c, s = cos(a), sin(a)
    sign(QX + (RO - 9) * c, QY - (RO - 9) * s, 3.5, True, RED)
    poly([(QX + RO * c, QY - RO * s), (QX + (RO + 46) * c, QY - (RO + 46) * s)])
    head(QX + (RO + 42) * c, QY - (RO + 42) * s, c, -s)
add(f'<circle cx="{QX + RC * S}" cy="{QY}" r="7" fill="{RED}"/>')
sign(QX + RC * S, QY, 4, True, "#fff")
text(QX, 322, "charge q in a cavity: −q on the wall, +q outside")
add("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(OUT) + "\n", encoding="utf-8")
