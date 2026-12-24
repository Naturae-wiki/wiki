"""Coriolis deflection at latitude 45 degrees north.

Left: tracks of bodies launched at 10 m/s in six directions, with no other horizontal force, during
four hours: arcs of circles of radius v/f = 97 km, all bending to the right. Right: forces on
the air that circulates around a low in the northern hemisphere (schematic).
Used by content/mechanics/kinematics/coriolis-force.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/kinematics/coriolis-on-the-earth.py
"""
from math import cos, hypot, pi, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 320


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript, returning to the baseline afterwards."""
    return f'<tspan font-size="9" dy="3">{s}</tspan><tspan dy="-3">\u200b</tspan>'


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def line(d, color=INK, width=1.0, dash=""):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{style}/>'


def poly(points, color=INK, width=2.0, dash=""):
    return line("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def arrow(x, y, dx, dy, color=INK, width=2.0, dash=""):
    """Arrow from (x, y) with components (dx, dy) in pixels; dy > 0 points down."""
    n = hypot(dx, dy)
    ux, uy = dx / n, dy / n
    bx, by = x + dx - 9 * ux, y + dy - 9 * uy
    head = f"{x + dx:.1f},{y + dy:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} {bx + 4 * uy:.1f},{by - 4 * ux:.1f}"
    return (line(f"M{x:.1f} {y:.1f}L{bx:.1f} {by:.1f}", color, width, dash)
            + f'<polygon points="{head}" fill="{color}"/>')


def dot(x, y, color=INK, r=5.0, fill=None):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

OMEGA = 7.292e-5                                # rad/s
F = 2 * OMEGA * sin(radians(45))                # Coriolis parameter, 1/s
V, HOURS = 10.0, 4.0                            # m/s, h
RADIUS = V / F / 1000                           # km

# --- Left: six launches ---
CX, CY, S = 160, 172, 0.86                      # launch point, pixels per km
out.append(text(CX, 18, "free tracks in 4 h at 10 m/s, 45° N", anchor="middle"))
for k in range(6):
    a = pi / 2 + k * pi / 3                     # launch direction
    length = V * HOURS * 3.6
    out.append(line(f"M{CX} {CY}l{S * length * cos(a):.1f} {-S * length * sin(a):.1f}", INK, 0.9, "4 3"))
    # Clockwise circle: the direction of motion is a - F t.
    pts = [(CX + S * RADIUS * (sin(a) - sin(a - b)), CY - S * RADIUS * (cos(a - b) - cos(a)))
           for b in (F * HOURS * 3600 * i / 16 for i in range(17))]
    out.append(poly(pts[:-1], RED))
    out.append(arrow(*pts[-2], pts[-1][0] - pts[-2][0], pts[-1][1] - pts[-2][1], RED))
out.append(dot(CX, CY, INK, 4))
out.append(arrow(28, 92, 0, -34, INK, 1.5))
out.append(text(28, 52, "N", anchor="middle"))
out.append(line(f"M22 296h{S * 50:.1f}M22 292v8M{22 + S * 50:.1f} 292v8"))
out.append(text(72, 300, "50 km"))
out.append(text(CX + 20, 300, "dashed: without rotation"))

# --- Right: air around a low ---
LX, LY = 500, 172
out.append(text(LX, 18, "air around a low, northern hemisphere", anchor="middle"))
for r in (36, 70, 104):
    out.append(f'<circle cx="{LX}" cy="{LY}" r="{r}" fill="none" stroke="{INK}" stroke-width="0.8"/>')
out.append(text(LX, LY + 5, "L", anchor="middle"))
for deg in (45, 165, 285):
    a = radians(deg)
    x, y = LX + 70 * cos(a), LY - 70 * sin(a)
    out.append(arrow(x, y, -46 * cos(a), 46 * sin(a), BLUE))
    out.append(arrow(x, y, 38 * cos(a), -38 * sin(a), OCHRE, 2.2, "6 3"))
    out.append(arrow(x, y, -58 * sin(a), -58 * cos(a), RED, 3))
    out.append(dot(x, y, INK, 3.5))
out.append(arrow(372, 300, 26, 0, BLUE))
out.append(text(402, 304, "pressure", BLUE))
out.append(arrow(466, 300, 26, 0, OCHRE, 2.2, "6 3"))
out.append(text(496, 304, "Coriolis", OCHRE))
out.append(arrow(556, 300, 26, 0, RED, 3))
out.append(text(586, 304, "wind", RED))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
