"""Motion on an ellipse, x = A cos(wt), y = B sin(wt): the path and the hodograph.

Left: velocity and acceleration at four points of the path. Right: the same velocities drawn
from one origin; their tips trace the hodograph, and the acceleration is tangent to it.
Used by content/mechanics/kinematics/curvilinear-motion.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/kinematics/curvilinear-velocity-hodograph.py
"""
from math import cos, hypot, pi, radians, sin
from pathlib import Path
from re import sub as sub_tags

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 296
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def path(d, color=INK, width=1.0, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def line(points, color=INK, width=1.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def arrow(x, y, dx, dy, color, width=2.0, dash=""):
    """Arrow from the pixel (x, y) by (dx, dy), with a filled head."""
    n = hypot(dx, dy)
    ux, uy = dx / n, dy / n
    tx, ty = x + dx, y + dy
    bx, by = tx - 9 * ux, ty - 9 * uy
    line([(x, y), (bx, by)], color, width, dash)
    out.append(f'<polygon points="{tx:.1f},{ty:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} '
               f'{bx + 4 * uy:.1f},{by - 4 * ux:.1f}" fill="{color}"/>')


def dot(x, y, color=INK, r=4.5):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def text(x, y, s, anchor="start", color=INK, size=12):
    if "<tspan" in s and anchor != "start":     # some renderers anchor each tspan separately
        width = 0.6 * size * len(sub_tags("<[^>]*>", "", s))
        x, anchor = x - (width / 2 if anchor == "middle" else width), "start"
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}">{s}</text>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


A, B, OM = 30.0, 20.0, 0.5      # semi-axes in m, angular frequency in rad/s
POINTS = [(0, "1"), (45, "2"), (90, "3"), (135, "4")]
CX, CY, S = 175, 152, 4.0       # path: centre and pixels per metre
SV, SA = 4.6, 9.0               # pixels per m/s and per m/s^2
OX, OY, HV, HA = 575, 152, 10.0, 7.0    # hodograph: origin, pixels per m/s, per m/s^2


def state(p):
    return ((A * cos(p), B * sin(p)), (-A * OM * sin(p), B * OM * cos(p)),
            (-A * OM**2 * cos(p), -B * OM**2 * sin(p)))


ring = [2 * pi * i / 72 for i in range(73)]
ring_part = [p - pi / 6 for p in ring if p <= 7 * pi / 6 + 0.01]
text(CX, 20, "path, with velocity and acceleration", "middle")
text(OX - 40, 20, "hodograph: velocities from one origin", "middle")
line([(CX + S * state(p)[0][0], CY - S * state(p)[0][1]) for p in ring], INK, 1.2)
line([(OX + HV * state(p)[1][0], OY - HV * state(p)[1][1]) for p in ring_part], INK, 1, "4 4")
R_OFF = {"1": (12, 14), "2": (12, 2), "3": (8, -10), "4": (-6, -10)}
V_OFF = {"1": (2, -7), "2": (8, -8), "3": (-14, 3), "4": (-14, 10)}
for deg, name in POINTS:
    r, v, a = state(radians(deg))
    x, y = CX + S * r[0], CY - S * r[1]
    arrow(x, y, SV * v[0], -SV * v[1], BLUE)
    arrow(x, y, SA * a[0], -SA * a[1], RED, 2, "5 3")
    dot(x, y)
    text(x + R_OFF[name][0], y + R_OFF[name][1], name, "middle", size=13)
    hx, hy = OX + HV * v[0], OY - HV * v[1]
    arrow(OX, OY, HV * v[0], -HV * v[1], BLUE)
    arrow(hx, hy, HA * a[0], -HA * a[1], RED, 2, "5 3")
    text(hx + V_OFF[name][0], hy + V_OFF[name][1], name, "middle", size=13)
dot(OX, OY)
line([(CX - 6, CY), (CX + 6, CY)])
line([(CX, CY - 6), (CX, CY + 6)])
arrow(150, 272, 34, 0, BLUE)
text(192, 276, f"velocity {it('v')}")
arrow(300, 272, 34, 0, RED, 2, "5 3")
text(342, 276, f"acceleration {it('a')}")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
