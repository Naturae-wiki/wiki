"""Two bodies of water, or of rock, shaped by the centrifugal force.

Left: section of a bucket of radius 0.10 m turning at two turns per second; the surface is
perpendicular to effective gravity at every point. Right: section of the Earth, showing how the
centrifugal acceleration tilts the plumb line (strongly exaggerated).
Used by content/mechanics/kinematics/centrifugal-force.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/kinematics/centrifugal-bucket-and-earth.py
"""
from math import cos, hypot, pi, radians, sin, sqrt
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

G, OMEGA, RIM, DEPTH = 9.81, 4 * pi, 0.10, 0.11  # m/s^2, rad/s, m, m

# --- Left: the bucket ---
CX, FLOOR, S = 160, 285, 1000                    # axis, bottom of the bucket, pixels per metre
RISE = OMEGA**2 * RIM**2 / (2 * G)


def surface(r):
    """Height of the water; the volume is that of the water at rest."""
    return DEPTH - RISE / 2 + OMEGA**2 * r**2 / (2 * G)


pts = [(CX + S * RIM * i / 20, FLOOR - S * surface(RIM * i / 20)) for i in range(-20, 21)]
fill = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f"V{FLOOR}H{CX - S * RIM:.0f}Z"
out.append(f'<path d="{fill}" fill="{BLUE}" fill-opacity="0.13"/>')
out.append(poly(pts, BLUE))
out.append(line(f"M{CX - 100} 90V{FLOOR}H{CX + 100}V90", INK, 2))
out.append(line(f"M{CX} 48V{FLOOR}", INK, 0.8, "8 3 2 3"))
yr = FLOOR - S * DEPTH
out.append(line(f"M{CX - 100} {yr:.1f}H{CX + 100}", INK, 1, "4 3"))
out.append(text(CX - 94, yr - 6, "level at rest"))
out.append(text(CX, 18, "water in a turning bucket", anchor="middle"))
out.append(line(f"M{CX - 16} 52A16 5 0 0 0 {CX + 12} 55", INK, 1.3))
out.append(arrow(CX + 8, 56.5, 9, -4, INK, 1.3))
out.append(text(CX + 24, 58, it("ω")))
r = 0.055                                        # the point where the forces are drawn
x, y, k = CX + S * r, FLOOR - S * surface(r), 4.2
fx, fy = k * OMEGA**2 * r, k * G
out.append(line(f"M{x + fx:.1f} {y:.1f}V{y + fy:.1f}H{x:.1f}", INK, 0.7, "2 3"))
out.append(arrow(x, y, 0, fy, INK))
out.append(arrow(x, y, fx, 0, OCHRE, 2.2, "6 3"))
out.append(arrow(x, y, fx, fy, RED, 2.4))
out.append(dot(x, y, INK, 3.5))
out.append(text(x - 6, y + 38, it("m") + it("g"), INK, "end"))
out.append(text(CX + 108, y + 4, it("mω") + "²" + it("R"), OCHRE))
out.append(text(CX + 108, y + 45, it("m") + it("g") + sub("eff"), RED))

# --- Right: the Earth ---
EX, EY, RE, LAT = 455, 172, 105, radians(45)
out.append(text(EX + 20, 18, "plumb line on the turning Earth (not to scale)", anchor="middle"))
out.append(f'<circle cx="{EX}" cy="{EY}" r="{RE}" fill="{GREEN}" fill-opacity="0.1" stroke="{INK}" stroke-width="1.5"/>')
out.append(line(f"M{EX} 48V295", INK, 0.8, "8 3 2 3"))
out.append(line(f"M{EX} {EY}H{EX + RE}", INK, 0.8))
out.append(line(f"M{EX - 16} 52A16 5 0 0 0 {EX + 12} 55", INK, 1.3))
out.append(arrow(EX + 8, 56.5, 9, -4, INK, 1.3))
out.append(text(EX + 24, 58, it("ω")))
px, py = EX + RE * cos(LAT), EY - RE * sin(LAT)
out.append(line(f"M{EX} {EY}L{px:.1f} {py:.1f}", INK, 0.8, "2 3"))
out.append(line(f"M{EX} {py:.1f}H{px:.1f}", INK, 0.8, "4 3"))
out.append(text((EX + px) / 2 - 2, py - 5, it("R"), anchor="middle"))
out.append(line(f"M{EX + 26} {EY}A26 26 0 0 0 {EX + 26 * cos(LAT):.1f} {EY - 26 * sin(LAT):.1f}"))
out.append(text(EX + 31, EY - 6, it("λ")))
gx, gy = -88 * cos(LAT), 88 * sin(LAT)
c = 34
out.append(arrow(px, py, gx, gy, INK))
out.append(arrow(px, py, c, 0, OCHRE, 2.2, "6 3"))
out.append(arrow(px, py, gx + c, gy, RED, 2.4))
out.append(line(f"M{px + gx:.1f} {py + gy:.1f}h{c}", OCHRE, 1, "2 3"))
out.append(dot(px, py, INK, 3.5))
out.append(text(px + c + 6, py + 4, it("ω") + "²" + it("R"), OCHRE))
out.append(text(px - 8, py + 46, it("g") + sub("eff"), RED))
out.append(text(px + gx / 2 - 8, py + gy / 2 - 3, it("g") + sub("0"), INK, "end"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
