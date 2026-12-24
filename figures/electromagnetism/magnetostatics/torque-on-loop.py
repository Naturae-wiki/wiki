"""Torque on a rectangular current loop in a uniform field, and torque and energy against angle.

Left: the loop seen edge on, with the forces on the two sides that run perpendicular to the page;
the directions are computed from I dl x B. Right: torque divided by mB, taken positive when it
increases the angle theta between the moment and the field, and energy divided by mB.
Used by content/electromagnetism/magnetostatics/magnetic-torque.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/magnetostatics/torque-on-loop.py
"""
from math import cos, pi, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 700, 320
THETA = radians(50)
CX, CY, HALF = 150, 165, 82            # centre and half width of the loop seen edge on
X0, X1, YM, AMP = 385, 670, 150, 95    # graph: angles from -180 to 180 degrees, zero line, unit


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def arrow(x, y, dx, dy, color, width=2.2):
    """Arrow from pixel (x, y) by (dx, dy)."""
    n = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / n, dy / n
    tx, ty = x + dx, y + dy
    bx, by = tx - 10 * ux, ty - 10 * uy
    return (f'<path d="M{x:.1f} {y:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="{width}"/>'
            f'<polygon points="{tx:.1f},{ty:.1f} {bx - 4.5 * uy:.1f},{by + 4.5 * ux:.1f} '
            f'{bx + 4.5 * uy:.1f},{by - 4.5 * ux:.1f}" fill="{color}"/>')


def curve(f):
    pts = []
    for i in range(61):
        t = -pi + 2 * pi * i / 60
        pts.append(f"{X0 + (X1 - X0) * i / 60:.1f},{YM - AMP * f(t):.1f}")
    return " ".join(pts)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="14" fill="{INK}">']
# Field
for y in (45, 285):
    out.append(arrow(20, y, 270, 0, GREEN, 1.4))
out.append(f'<text x="298" y="290" fill="{GREEN}">{it("B")}</text>')
out.append(f'<path d="M{CX} {CY}h130" stroke="{GREEN}" stroke-dasharray="3 4"/>')
# Loop: along d, perpendicular to m. The side at +d has the current out of the page (d x z = m).
mx, my = cos(THETA), sin(THETA)
dx, dy = -sin(THETA), cos(THETA)
ends = [(CX + s * HALF * dx, CY - s * HALF * dy, s) for s in (1, -1)]
out.append(f'<path d="M{ends[0][0]:.1f} {ends[0][1]:.1f}L{ends[1][0]:.1f} {ends[1][1]:.1f}" '
           f'stroke="{INK}" stroke-width="4"/>')
for x, y, s in ends:
    fy = s                               # z x B(x) = +y for current out of the page
    out.append(arrow(x, y - fy * 9, 0, -fy * 50, RED))
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
    if s > 0:
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3"/>')
    else:
        out.append(f'<path d="M{x - 5:.1f} {y - 5:.1f}l10 10m0 -10l-10 10" stroke="{INK}" stroke-width="1.6"/>')
    out.append(f'<text x="{x - 22:.1f}" y="{y - fy * 38 + 5:.1f}" fill="{RED}">{it("F")}</text>')
out.append(arrow(CX, CY, 95 * mx, -95 * my, BLUE, 2.6))
out.append(f'<text x="{CX + 95 * mx + 8:.1f}" y="{CY - 95 * my + 2:.1f}" fill="{BLUE}">{it("m")}</text>')
r = 38
out.append(f'<path d="M{CX + r} {CY}A{r} {r} 0 0 0 {CX + r * mx:.1f} {CY - r * my:.1f}" fill="none" stroke="{INK}"/>')
out.append(f'<text x="{CX + 43}" y="{CY - 14}">{it("θ")}</text>')
# Sense of rotation: clockwise, from m towards B
a0, a1, r = radians(38), radians(8), 112
x0, y0 = CX + r * cos(a0), CY - r * sin(a0)
x1, y1 = CX + r * cos(a1), CY - r * sin(a1)
out.append(f'<path d="M{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{INK}" '
           'stroke-width="1.6" stroke-dasharray="5 3"/>')
out.append(f'<polygon points="{x1 + 1.5:.1f},{y1 + 10:.1f} {x1 - 5:.1f},{y1 - 1:.1f} {x1 + 5:.1f},{y1 + 1:.1f}"/>')
out.append(f'<text x="{CX + 116}" y="{CY - 45}">turns</text>')
# Graph
out.append(f'<path d="M{X0} {YM - 110}V{YM + 110}M{X0} {YM}H{X1}" fill="none" stroke="{INK}"/>')
for d in (-180, -90, 0, 90, 180):
    x = X0 + (X1 - X0) * (d + 180) / 360
    out.append(f'<path d="M{x:.1f} {YM - 3}v6" stroke="{INK}"/>')
    out.append(f'<text x="{x:.1f}" y="{YM + 127}" font-size="13" text-anchor="middle">'
               f'{str(d).replace("-", "−")}°</text>')
for v, s in ((1, "1"), (0, "0"), (-1, "−1")):
    out.append(f'<path d="M{X0} {YM - v * AMP}h-4" stroke="{INK}"/>')
    out.append(f'<text x="{X0 - 8}" y="{YM - v * AMP + 5}" font-size="13" text-anchor="end">{s}</text>')
out.append(f'<polyline points="{curve(lambda t: -sin(t))}" fill="none" stroke="{RED}" stroke-width="2.4"/>')
out.append(f'<polyline points="{curve(lambda t: -cos(t))}" fill="none" stroke="{BLUE}" stroke-width="2.4" '
           'stroke-dasharray="7 4"/>')
xm = (X0 + X1) / 2
out.append(f'<circle cx="{xm}" cy="{YM + AMP}" r="4.5" fill="{BLUE}"/>')
out.append(f'<text x="{xm}" y="{YM + 148}" text-anchor="middle">angle θ from B to m</text>')
out.append(f'<path d="M400 20h28" stroke="{RED}" stroke-width="2.4"/><text x="434" y="25">torque / {it("mB")}</text>')
out.append(f'<path d="M545 20h28" stroke="{BLUE}" stroke-width="2.4" stroke-dasharray="7 4"/>'
           f'<text x="579" y="25">energy / {it("mB")}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
