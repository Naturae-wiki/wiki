"""Forces on a body rolling down an incline, and the friction it needs.

Left: weight, normal force and static friction, which points up the slope (20 degrees).
Right: smallest coefficient of static friction for rolling without slipping,
beta tan(theta)/(1 + beta), with beta = I_cm/(M R^2).
Used by content/mechanics/rigid-body/rolling-motion.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/rigid-body/rolling-incline-forces.py
"""
from math import hypot, pi, cos, sin, radians
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 660, 300


def it(s, sub=""):
    """Italic symbol with an optional upright subscript."""
    tail = f'<tspan dy="4" font-size="11">{sub}</tspan><tspan dy="-4">&#8203;</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{tail}'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(x1, y1, x2, y2, color=INK, w=1.2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{color}" '
            f'stroke-width="{w}" fill="none"{d}/>')


def poly(pts, color=INK, w=2, dash="", fill="none", extra=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" stroke="{color}" stroke-width="{w}" fill="{fill}"{d}{extra}/>'


def arrow(x1, y1, x2, y2, color=INK, w=2, dash=""):
    """Arrow from (x1, y1) to (x2, y2), in pixels."""
    n = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    head = f"{x2:.1f},{y2:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} {bx + 4 * uy:.1f},{by - 4 * ux:.1f}"
    return line(x1, y1, bx, by, color, w, dash) + f'<polygon points="{head}" fill="{color}"/>'


def dot(x, y, color=INK, r=4):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


def circle(x, y, r, fill="#e8e1d6", color=INK, w=2):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{color}" stroke-width="{w}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

TH = radians(20)
ux, uy = cos(TH), sin(TH)            # down the slope, in pixels (y grows downwards)
nx, ny = sin(TH), -cos(TH)           # outwards normal
x0, y0 = 20, 150
x1 = 300
y1 = y0 + (x1 - x0) * uy / ux
out.append(poly([(x0, y0), (x1, y1), (x0, y1), (x0, y0)], INK, 1.6, "", "#f0eadf"))
s, R = 135, 40
px, py = x0 + s * ux, y0 + s * uy
cx, cy = px + R * nx, py + R * ny
out.append(circle(cx, cy, R, "#ffffff"))
MG = 95
out.append(arrow(cx, cy, cx, cy + MG, BLUE) + text(cx - 8, cy + MG - 8, f'{it("M")}{it("g")}', BLUE, "end"))
n = MG * cos(TH)
out.append(arrow(px, py, px + n * nx, py + n * ny, GREEN) + text(px + n * nx + 9, py + n * ny + 6, it("N"), GREEN, "start"))
f = 42                               # longer than to scale, to be readable
out.append(arrow(px, py, px - f * ux, py - f * uy, RED, 2.6) + text(px - f * ux, py - f * uy + 18, it("f"), RED))
out.append(dot(cx, cy) + dot(px, py, RED, 3.5))
sx, sy = cx + 64 * ux, cy + 64 * uy
out.append(arrow(sx, sy, sx + 48 * ux, sy + 48 * uy, INK, 1.6, "5 3") + text(sx + 30, sy - 2, it("a")))
out.append(text(x1 - 62, y1 - 7, "θ") + f'<path d="M{x1 - 48} {y1:.1f}A48 48 0 0 1 {x1 - 48 * ux:.1f} {y1 - 48 * uy:.1f}" fill="none" stroke="{INK}"/>')


def gx(deg):
    return 385 + deg / 45 * 190


def gy(m):
    return 245 - m / 0.55 * 210


out.append(poly([(gx(0), gy(0.55)), (gx(0), gy(0)), (gx(45), gy(0))], INK, 1.2))
for d in (0, 15, 30, 45):
    out.append(line(gx(d), gy(0), gx(d), gy(0) + 4) + text(gx(d), gy(0) + 18, f"{d}°"))
for m in (0, 0.1, 0.2, 0.3, 0.4, 0.5):
    out.append(line(gx(0) - 4, gy(m), gx(0), gy(m)) + text(gx(0) - 8, gy(m) + 4, f"{m:g}", INK, "end"))
for name, b, c, dash in (("hoop", 1, RED, ""), ("cylinder", 0.5, GREEN, "7 4"), ("sphere", 0.4, BLUE, "2 3")):
    curve = [(gx(d), gy(b / (1 + b) * sin(radians(d)) / cos(radians(d)))) for d in range(0, 46, 3)]
    out.append(poly(curve, c, 2.4, dash))
    out.append(text(gx(45) + 6, curve[-1][1] + (7 if name == "sphere" else 0), name, c, "start"))
out.append(text(gx(22.5), 284, "slope θ"))
out.append(text(gx(24), 18, f'smallest {it("μ", "s")} for rolling'))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
