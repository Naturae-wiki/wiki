"""Foucault pendulum at the latitude of Paris.

Left: track of the bob seen from above during three oscillations after release from rest, with the
rate of turning exaggerated so that one oscillation turns the plane by 18 degrees. Right: the
Earth's angular velocity split into its vertical and horizontal parts.
Used by content/mechanics/kinematics/foucault-pendulum.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/kinematics/foucault-pendulum-precession.py
"""
from math import cos, hypot, pi, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 310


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

# --- Left: the track over the floor ---
CX, CY, A = 165, 168, 118                       # centre, amplitude in pixels
RATIO = 1 / 20                                  # Omega / omega_0; the true value is 1.4e-4


def track(phase):
    """Pixel position at phase = omega_0 t: x + iy = exp(-i Omega t)(cos + i RATIO sin)."""
    x0, y0 = cos(phase), RATIO * sin(phase)
    c, s = cos(RATIO * phase), -sin(RATIO * phase)
    return CX + A * (c * x0 - s * y0), CY - A * (s * x0 + c * y0)


out.append(text(CX, 18, "track of the bob from above (turning exaggerated)", anchor="middle"))
out.append(f'<circle cx="{CX}" cy="{CY}" r="{A}" fill="none" stroke="{INK}" stroke-width="0.8"/>')
out.append(poly([track(2 * pi * i / 30) for i in range(91)], RED, 1.6))
for n in range(4):
    x, y = track(2 * pi * n)
    out.append(dot(x, y, RED, 4))
    a = RATIO * 2 * pi * n
    out.append(text(CX + (A + 12) * cos(a), CY + (A + 12) * sin(a) + 4, str(n)))
arc = [(CX + (A + 30) * cos(radians(d)), CY + (A + 30) * sin(radians(d))) for d in range(4, 41, 4)]
out.append(poly(arc, BLUE, 1.5))
out.append(arrow(*arc[-1], -8 * sin(radians(42)), 8 * cos(radians(42)), BLUE, 1.5))
out.append(text(CX + 126, CY + 112, "clockwise", BLUE, "middle"))
out.append(text(CX, CY - A - 6, "N", anchor="middle"))
out.append(text(CX - A - 6, CY + 4, "W", anchor="end"))
out.append(text(CX, CY + A + 16, "S", anchor="middle"))

# --- Right: components of the Earth's rotation ---
EX, EY, RE, LAT = 470, 192, 98, radians(48.85)
L = 78                                          # pixel length of omega
out.append(text(EX + 25, 18, "the Earth's rotation, seen at latitude 49°", anchor="middle"))
out.append(f'<circle cx="{EX}" cy="{EY}" r="{RE}" fill="{GREEN}" fill-opacity="0.1" stroke="{INK}" stroke-width="1.5"/>')
out.append(line(f"M{EX} 76V304", INK, 0.8, "8 3 2 3"))
out.append(text(EX - 6, 304, "axis", anchor="end"))
out.append(line(f"M{EX + RE} {EY}H{EX}L{EX + RE * cos(LAT):.1f} {EY - RE * sin(LAT):.1f}", INK, 0.8))
out.append(line(f"M{EX + 26} {EY}A26 26 0 0 0 {EX + 26 * cos(LAT):.1f} {EY - 26 * sin(LAT):.1f}"))
out.append(text(EX + 31, EY - 6, it("λ")))
px, py = EX + RE * cos(LAT), EY - RE * sin(LAT)
up = (L * sin(LAT) * cos(LAT), -L * sin(LAT) * sin(LAT))
north = (-L * cos(LAT) * sin(LAT), -L * cos(LAT) * cos(LAT))
out.append(line(f"M{px + up[0]:.1f} {py + up[1]:.1f}L{px:.1f} {py - L:.1f}L{px + north[0]:.1f} {py + north[1]:.1f}", INK, 0.7, "2 3"))
out.append(arrow(px, py, 0, -L, INK))
out.append(arrow(px, py, *up, RED, 2.6))
out.append(arrow(px, py, *north, BLUE, 2, "6 3"))
out.append(dot(px, py, INK, 3.5))
out.append(text(px + 7, py - L + 4, it("ω")))
out.append(text(px + up[0] + 7, py + up[1] + 2, it("ω") + " sin " + it("λ"), RED))
out.append(text(px + up[0] + 7, py + up[1] + 17, "vertical", RED))
out.append(text(px + north[0] - 8, py + north[1] - 14, it("ω") + " cos " + it("λ"), BLUE, "end"))
out.append(text(px + north[0] - 8, py + north[1] + 1, "horizontal", BLUE, "end"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
