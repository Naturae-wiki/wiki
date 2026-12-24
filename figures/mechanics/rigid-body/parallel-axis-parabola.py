"""Parallel axis theorem: geometry of the proof, and a pendulum made of a rod and a disc.

Left: positions of a mass element measured from the centre of mass and from the other axis.
Right: moment of inertia of the pendulum (rod 0.50 kg, 1.0 m; disc 2.0 kg, radius 0.10 m, centred
0.90 m from the pivot) about parallel axes at distance s from the pivot: a parabola with its
minimum at the centre of mass.
Used by content/mechanics/rigid-body/parallel-axis-theorem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/rigid-body/parallel-axis-parabola.py
"""
from math import hypot, pi, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 340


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

# Left: a body seen along the axes.
cx, cy = 135, 160
body = [(cx + (105 + 9 * cos(3 * t)) * cos(t), cy + (92 + 9 * sin(2 * t)) * sin(t))
        for t in (2 * pi * i / 48 for i in range(49))]
out.append(poly(body, INK, 2, "", "#f0eadf"))
ax, ay = 192, 188
ex, ey = 150, 108
out.append(arrow(cx, cy, ax, ay, RED, 2.2) + text(157, 190, it("d"), RED))
out.append(arrow(cx, cy, ex, ey, BLUE, 2.2, "6 3") + text(134, 136, it("r′"), BLUE, "end"))
out.append(arrow(ax, ay, ex, ey, GREEN, 2.2, "2 3") + text(182, 146, it("r"), GREEN, "start"))
out.append(dot(cx, cy) + text(cx - 9, cy + 5, "CM", INK, "end"))
out.append(dot(ax, ay, RED) + text(ax + 2, ay + 19, "axis", RED))
out.append(f'<rect x="{ex - 5}" y="{ey - 10}" width="10" height="10" fill="{OCHRE}"/>' + text(ex + 9, ey - 5, f'd{it("m")}', INK, "start"))
out.append(text(cx, 22, "seen along the axes"))

# Right: I(s) for the pendulum.
M = 2.5
S_CM = (0.5 * 0.5 + 2 * 0.9) / M
I_TOP = 0.5 / 3 + 0.5 * 2 * 0.1 ** 2 + 2 * 0.9 ** 2
I_CM = I_TOP - M * S_CM ** 2


def gx(s):
    return 335 + s / 1.05 * 300


def gy(i):
    return 245 - i / 2 * 205


out.append(poly([(gx(0), gy(2)), (gx(0), gy(0)), (gx(1.05), gy(0))], INK, 1.2))
for i in (0, 0.5, 1, 1.5, 2):
    out.append(line(gx(0) - 4, gy(i), gx(0), gy(i)) + text(gx(0) - 8, gy(i) + 4, f"{i:g}", INK, "end"))
for s in (0, 0.2, 0.4, 0.6, 0.8, 1):
    out.append(line(gx(s), gy(0), gx(s), gy(0) + 4))
out.append(poly([(gx(s), gy(I_CM + M * (s - S_CM) ** 2)) for s in (i / 40 for i in range(42))], BLUE, 2.4))
out.append(line(gx(0), gy(I_CM), gx(1.05), gy(I_CM), INK, 1, "4 3"))
out.append(line(gx(S_CM), gy(0), gx(S_CM), gy(0.62), INK, 1, "4 3") + dot(gx(S_CM), gy(I_CM), INK, 5))
out.append(text(gx(S_CM), gy(0.62) - 8, f'CM: {it("I", "cm")} = {I_CM:.3f}'))
out.append(dot(gx(0), gy(I_TOP), RED, 5) + text(gx(0) + 12, gy(I_TOP) - 2, f'pivot: {it("I")} = {I_TOP:.3f}', RED, "start"))
s = 0.2
v = I_CM + M * (s - S_CM) ** 2
out.append(arrow(gx(s), gy(I_CM), gx(s), gy(v) + 1, RED, 1.8) + text(gx(s) + 9, gy(0.42), f'{it("M")}{it("d")}²', RED, "start"))
out.append(text(gx(0.55), 22, f'moment of inertia {it("I")} (kg m²)'))
# The pendulum itself, lying under the axis to scale.
out.append(f'<rect x="{gx(0):.1f}" y="279" width="{gx(1) - gx(0):.1f}" height="6" fill="#d9cfbf" stroke="{INK}"/>')
out.append(circle(gx(0.9), 282, gx(0.1) - gx(0), "#d9cfbf", INK, 1.5) + dot(gx(0), 282, RED, 4) + dot(gx(S_CM), 282, INK, 4))
out.append(text(gx(0.5), 330, "axis position from the pivot, ticks every 0.2 m"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
