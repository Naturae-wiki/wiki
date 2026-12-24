"""A particle trapped in a magnetic bottle, and the loss cone in velocity space.

Left: numerically integrated orbit of a positive ion in the axisymmetric field
B_z = B0 (1 + z^2/L^2), B_r = -B0 r z/L^2, seen from the side, with the field lines
r = r0/sqrt(1 + z^2/L^2). The pitch angle at the centre is 45 degrees, so the theory puts the
turning points where B = 2 B0, at z = -L and z = +L. Right: velocity space at the centre for a
bottle of mirror ratio 4, whose loss cone has a half-angle of 30 degrees.
Used by content/plasma-physics/basic-concepts/magnetic-mirrors-and-adiabatic-invariants.md.

Writes a small hand-built SVG (no matplotlib) next to this script. Run it to print how well the
magnetic moment is conserved along the computed orbit.
"""
from math import cos, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330
RL, R0 = 0.05, 0.40            # Larmor radius v/omega_c at B0, and radius of the guiding line, over L


def field(x, y, z):
    return -x * z, -y * z, 1 + z * z


def rhs(s):
    x, y, z, a, b, c = s
    bx, by, bz = field(x, y, z)
    return a, b, c, (b * bz - c * by) / RL, (c * bx - a * bz) / RL, (a * by - b * bx) / RL


def orbit(pitch, half_bounces):
    """Runge-Kutta orbit from the centre; returns the states from the first to the last turn."""
    p, dt = radians(pitch), 2 * pi * RL / 160
    s, out, turns = [0, R0 + RL * sin(p), 0, sin(p), 0, cos(p)], [], 0
    while turns <= half_bounces:
        k1 = rhs(s)
        k2 = rhs([u + dt / 2 * v for u, v in zip(s, k1)])
        k3 = rhs([u + dt / 2 * v for u, v in zip(s, k2)])
        k4 = rhs([u + dt * v for u, v in zip(s, k3)])
        new = [u + dt / 6 * (a + 2 * b + 2 * c + d) for u, a, b, c, d in zip(s, k1, k2, k3, k4)]
        turns += par(new)[0] * par(s)[0] < 0
        s = new
        if turns >= 1:
            out.append(s)
    return out


def par(s):
    """Velocity along the field, and magnetic moment in units of m v^2 / B0."""
    b = field(*s[:3])
    n = sqrt(sum(u * u for u in b))
    v = sum(u * w for u, w in zip(b, s[3:])) / n
    return v, (1 - v * v) / (2 * n)


def text(x, y, s, anchor="start", color=INK):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def head(x, y, dx, dy, color=INK):
    n = sqrt(dx * dx + dy * dy)
    u, v = dx / n, dy / n
    bx, by = x - 9 * u, y - 9 * v
    return (f'<path d="M{x:.1f} {y:.1f}L{bx - 4.5 * v:.1f} {by + 4.5 * u:.1f}'
            f'L{bx + 4.5 * v:.1f} {by - 4.5 * u:.1f}z" fill="{color}"/>')


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- left: the bottle ---
XC, YC, SX, SY, ZM = 200, 165, 115, 165, 1.5


def px(z, r):
    return XC + SX * z, YC - SY * r


for r0 in (0.6, 0.4, 0.2, 0, -0.2, -0.4, -0.6):
    pts = [px(z, r0 / sqrt(1 + z * z)) for z in [ZM * i / 15 for i in range(-15, 16)]]
    if r0 == 0:
        pts = [pts[0], pts[-1]]
    o.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
             + f'" fill="none" stroke="{INK}" stroke-opacity="0.55"/>')
    (xa, ya), (xb, yb) = pts[-2], pts[-1]
    o.append(head(xb, yb, xb - xa, yb - ya))
for s in (-1, 1):                    # the two coils, cut by the plane of the page
    for t in (-1, 1):
        o.append(f'<rect x="{XC + s * 172 - 9}" y="{YC + t * 90 - 9}" width="18" height="18" '
                 f'fill="{INK}" fill-opacity="0.75"/>')
path = orbit(45, 1)
o.append('<polyline points="' + " ".join("{:.1f},{:.1f}".format(*px(s[2], s[1])) for s in path[::8])
         + f'" fill="none" stroke="{RED}" stroke-width="1.7"/>')
for z in (-1, 1):
    x = px(z, 0)[0]
    o.append(f'<path d="M{x:.0f} 48V282" stroke="{BLUE}" stroke-dasharray="6 4" stroke-width="1.5"/>')
    o.append(text(x, 40, "B = 2B₀", "middle", BLUE))
o.append(text(XC, 40, "B = B₀", "middle"))
o.append(text(XC, 304, "ion turns back at the dashed lines", "middle"))
# --- right: velocity space ---
OX, OY, R = 512, 175, 88
a = radians(30)
for s in (-1, 1):
    x, y = s * R * cos(a), R * sin(a)
    o.append(f'<path d="M{OX} {OY}L{OX + x:.1f} {OY - y:.1f}A{R} {R} 0 0 {(s + 1) // 2} '
             f'{OX + x:.1f} {OY + y:.1f}z" fill="{BLUE}" fill-opacity="0.22" stroke="{BLUE}" '
             'stroke-dasharray="6 4"/>')
o.append(f'<circle cx="{OX}" cy="{OY}" r="{R}" fill="none" stroke="{INK}"/>')
o.append(f'<path d="M{OX - 100} {OY}H{OX + 125}M{OX} {OY + 96}V{OY - 106}" stroke="{INK}"/>')
o.append(head(OX + 134, OY, 1, 0) + head(OX, OY - 112, 0, -1))
o.append(text(OX + 93, OY + 20, "along B") + text(OX, OY - 120, "across B", "middle"))
o.append(text(OX - 10, OY - 55, "trapped", "end") + text(OX + 10, OY + 52, "trapped"))
o.append(text(OX - 36, OY - 7, "lost", "end", BLUE) + text(OX + 38, OY - 7, "lost", "start", BLUE))
o.append(text(OX, 304, "velocities at the centre", "middle"))
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
if __name__ == "__main__":
    mus = [par(s)[1] for s in path]
    print("moment between", min(mus), max(mus), "; turning points", path[0][2], path[-1][2])
