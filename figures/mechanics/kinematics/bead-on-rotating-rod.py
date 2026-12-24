"""A bead sliding without friction on a rod that turns at a constant rate.

Left: seen from the ground, the bead spirals outwards, r = r0 cosh(omega t). Right: seen from the
rod, it moves along a straight line; the forces are drawn to scale at the end of the rod.
Used by content/mechanics/kinematics/fictitious-forces.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/kinematics/bead-on-rotating-rod.py
"""
from math import acosh, cos, cosh, hypot, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 300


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

OMEGA, R0, ROD, MASS = 4.0, 0.10, 0.50, 0.050   # rad/s, m, m, kg
T_END = acosh(ROD / R0) / OMEGA                 # time to reach the end of the rod

# --- Left: the ground ---
CX, CY, S = 185, 235, 330                       # pixel position of the axis, pixels per metre


def ground(t, r=None):
    r = R0 * cosh(OMEGA * t) if r is None else r
    return CX + S * r * cos(OMEGA * t), CY - S * r * sin(OMEGA * t)


out.append(text(170, 18, "seen from the ground: a spiral", anchor="middle"))
for k in range(6):                              # the rod at equal time intervals
    x, y = ground(k * T_END / 5, ROD)
    out.append(line(f"M{CX} {CY}L{x:.1f} {y:.1f}", INK, 1.6 if k in (0, 5) else 0.7, "" if k in (0, 5) else "4 3"))
out.append(poly([ground(i * T_END / 40) for i in range(41)], RED))
for k in range(6):
    out.append(dot(*ground(k * T_END / 5), RED, 4.5, None if k in (0, 5) else "#fff"))
out.append(dot(CX, CY, INK, 3))
out.append(text(CX, CY + 20, "axis", anchor="middle"))
out.append(text(CX + S * ROD + 6, CY + 20, "start", anchor="end"))
arc = [(CX + 183 * cos(a / 20), CY - 183 * sin(a / 20)) for a in range(4, 15)]
out.append(poly(arc, BLUE, 1.5))
out.append(arrow(*arc[-1], -8 * sin(0.72), -8 * cos(0.72), BLUE, 1.5))
out.append(text(CX + 172, CY - 84, it("ω"), BLUE))

# --- Right: the rod ---
AX, AY, F = 410, 160, 125                       # axis, rod height, pixels per newton
v = OMEGA * sqrt(ROD**2 - R0**2)
f_cf, f_cor = MASS * OMEGA**2 * ROD, 2 * MASS * OMEGA * v
xe = AX + 0.8 * 0.5 * S
out.append(text(520, 18, "seen from the rod: a straight line", anchor="middle"))
out.append(line(f"M{AX} {AY}H{xe:.1f}", INK, 1.6))
out.append(dot(AX, AY, INK, 3))
out.append(text(AX, AY + 20, "axis", anchor="middle"))
for k in range(5):
    out.append(dot(AX + 0.8 * S * R0 * cosh(OMEGA * k * T_END / 5), AY, RED, 4.5, "#fff"))
out.append(arrow(xe, AY, F * f_cf, 0, OCHRE, 2.2, "6 3"))
out.append(arrow(xe, AY, 0, F * f_cor, BLUE, 2.2, "6 3"))
out.append(arrow(xe, AY, 0, -F * f_cor, INK, 2.2))
out.append(dot(xe, AY, RED, 5.5))
out.append(text(xe + 10, AY + 18, "centrifugal", OCHRE))
out.append(text(xe + 10, AY + 33, f"{f_cf:.2f} N", OCHRE))
out.append(text(xe + 10, AY + 78, "Coriolis", BLUE))
out.append(text(xe + 10, AY + 93, f"{f_cor:.2f} N", BLUE))
out.append(text(xe + 10, AY - 88, "push of the rod"))
out.append(text(xe + 10, AY - 73, f"{f_cor:.2f} N (real)"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
