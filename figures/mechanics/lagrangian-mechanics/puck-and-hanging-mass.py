"""A puck on a smooth table tied through a hole to a hanging mass. Left: path of the puck seen from
above, with dots at equal time steps. Right: the effective potential energy of the radial motion,
and the function obtained by the mistake of putting p_theta into L.
Used by content/mechanics/lagrangian-mechanics/cyclic-coordinates.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/lagrangian-mechanics/puck-and-hanging-mass.py
"""
from math import cos, hypot, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
M, MH, G = 0.20, 0.30, 9.81 # puck (kg), hanging mass (kg), gravity (m/s^2)
R0, V0 = 0.50, 1.50         # starting radius (m) and tangential speed (m/s)
P = M * R0 * V0             # conserved angular momentum, kg m^2/s

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, extra="", fill="none"):
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(points):
    """SVG path data through a list of pixel points."""
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)


def dot(x, y, color=INK, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color=INK, width=2.0, size=8):
    """Straight arrow with a filled head."""
    d = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    bx, by, h = x1 - size * ux, y1 - size * uy, size * 0.42
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<polygon points="{x1:.1f},{y1:.1f} {bx - h * uy:.1f},{by + h * ux:.1f} '
               f'{bx + h * uy:.1f},{by - h * ux:.1f}" fill="{color}"/>')



def veff(r, sign=1):
    """Effective potential energy in joules; sign = -1 gives the wrong version."""
    return sign * P * P / (2 * M * r * r) + MH * G * r


def rate(s):
    """Time derivative of (r, r', theta)."""
    r, v, _ = s
    return v, (P * P / (M * r ** 3) - MH * G) / (M + MH), P / (M * r * r)


def rk4(s, dt):
    a = rate(s)
    b = rate([x + dt / 2 * k for x, k in zip(s, a)])
    c = rate([x + dt / 2 * k for x, k in zip(s, b)])
    d = rate([x + dt * k for x, k in zip(s, c)])
    return [x + dt / 6 * (p + 2 * q + 2 * u + w) for x, p, q, u, w in zip(s, a, b, c, d)]


CX, CY, S = 160, 168, 250   # centre of the table view and pixels per metre


def spot(s):
    return CX + S * s[0] * cos(s[2]), CY - S * s[0] * sin(s[2])


# --- Left: path over one full radial oscillation, 0.918 s ---
state, dt, track, dots = [R0, 0.0, 0.0], 0.001, [], []
rmin = R0
for i in range(919):
    if i % 13 == 0:
        track.append(spot(state))
    if i % 51 == 0:
        dots.append(spot(state))
    rmin = min(rmin, state[0])
    state = rk4(state, dt)
for r in (R0, rmin):
    out.append(f'<circle cx="{CX}" cy="{CY}" r="{S * r:.1f}" fill="none" stroke="{INK}" stroke-width="0.8" '
               'stroke-dasharray="3 3"/>')
path(curve(track), BLUE, 2.2)
for x, y in dots[1:]:
    dot(x, y, BLUE, 3.2)
x, y = dots[0]
arrow(x, y, x, y - 52, RED)
dot(x, y, INK, 5)
text(x + 7, y - 40, "1.5 m/s", RED, "start")
dot(CX, CY, INK, 3.5)
text(CX, CY + 18, "hole")
text(CX, 22, "seen from above, a dot every 0.051 s")
text(CX, CY + S * R0 + 18, "dashed: 0.50 m and 0.24 m")

# --- Right: effective potential ---
X0, SX, Y0 = 400, 410, 270


def gx(r):
    return X0 + SX * r


def gy(e):
    return 215 - 62 * e


path(f"M{X0} 30V{Y0}H{gx(0.6):.1f}")
path("".join(f"M{gx(i / 10):.1f} {Y0}v4" for i in range(7)) + "".join(f"M{X0} {gy(e / 2):.1f}h-4" for e in range(-1, 6)))
for i in range(0, 7, 2):
    text(gx(i / 10), Y0 + 17, f"{i / 10:.1f}")
for e in range(-1, 6):
    text(X0 - 8, gy(e / 2) + 4, f"{e / 2:.1f}".replace("-", "−"), INK, "end")
text(gx(0.3), Y0 + 37, f"distance {it('r')} from the hole (m)")
text(0, 0, "energy (J)", INK, "middle", ' transform="translate(356 150) rotate(-90)"')
path(curve([(gx(0.15 + 0.015 * i), gy(veff(0.15 + 0.015 * i))) for i in range(31)]), BLUE, 2.4)
path(curve([(gx(0.2 + 0.02 * i), gy(veff(0.2 + 0.02 * i, -1))) for i in range(21)]), RED, 2,
     ' stroke-dasharray="7 4"')
e = veff(R0)
path(f"M{gx(rmin):.1f} {gy(e):.1f}H{gx(R0):.1f}", INK, 1.8)
dot(gx(rmin), gy(e))
dot(gx(R0), gy(e))
text(gx(0.37), gy(e) - 8, f"{it('E')} = {e:.2f} J")
text(gx(0.2), gy(2.45), "effective potential energy", BLUE, "start")
for i, s in enumerate(("wrong sign: the puck", "would be drawn", "into the hole")):
    text(gx(0.315) - 3, gy(0) + 15 * i, s, RED, "start")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
