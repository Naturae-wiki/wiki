"""Where the kinetic energy of a spinning disc is.

Left: speeds grow in proportion to the distance from the axis; the dashed circle, at
r = R/2^(1/4) = 0.841 R, splits the energy in half. Right: fraction of the mass, (r/R)^2, and of
the kinetic energy, (r/R)^4, inside radius r.
Used by content/mechanics/rigid-body/rotational-kinetic-energy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/rigid-body/disc-energy-by-radius.py
"""
from math import hypot, pi, cos, sin
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"
W, H = 660, 290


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

cx, cy, R = 145, 150, 100
half = 0.5 ** 0.25
out.append(circle(cx, cy, R))
out.append(f'<circle cx="{cx}" cy="{cy}" r="{R * half:.1f}" fill="none" stroke="{OCHRE}" stroke-width="2" stroke-dasharray="6 4"/>')
for t in (0.5, 0.5 + 2 * pi / 3, 0.5 + 4 * pi / 3):
    for f in (0.25, 0.5, 0.75, 1):
        x, y = cx + R * f * cos(t), cy - R * f * sin(t)
        out.append(arrow(x, y, x - 62 * f * sin(t), y - 62 * f * cos(t), BLUE, 1.8) + dot(x, y, INK, 2.5))
    out.append(line(cx, cy, cx + R * cos(t), cy - R * sin(t), INK, 0.8))
out.append(dot(cx, cy))
out.append(text(cx, 278, f'speed {it("v")} = {it("ω")}{it("r")}', BLUE))


def gx(f):
    return 350 + f * 270


def gy(v):
    return 235 - v * 205


out.append(poly([(gx(0), gy(1)), (gx(0), gy(0)), (gx(1), gy(0))], INK, 1.2))
for v in (0, 0.5, 1):
    out.append(line(gx(0) - 4, gy(v), gx(0), gy(v)) + text(gx(0) - 8, gy(v) + 4, f"{v:g}", INK, "end"))
    out.append(line(gx(v), gy(0), gx(v), gy(0) + 4) + text(gx(v), gy(0) + 18, f"{v:g}"))
fs = [i / 40 for i in range(41)]
out.append(poly([(gx(f), gy(f ** 2)) for f in fs], INK, 2.2, "7 4"))
out.append(poly([(gx(f), gy(f ** 4)) for f in fs], RED, 2.6))
out.append(line(gx(half), gy(0), gx(half), gy(half ** 2), OCHRE, 1.8, "6 4"))
out.append(line(gx(0), gy(0.5), gx(half), gy(0.5), RED, 1, "2 3") + line(gx(0), gy(half ** 2), gx(half), gy(half ** 2), INK, 1, "2 3"))
out.append(dot(gx(half), gy(0.5), RED, 5) + dot(gx(half), gy(half ** 2), INK, 5))
out.append(text(gx(0) + 6, gy(half ** 2) - 7, "0.71 of the mass", INK, "start"))
out.append(text(gx(0) + 6, gy(0.5) - 7, "half of the energy", RED, "start"))
out.append(text(gx(half) - 5, gy(0.04), "0.84", OCHRE, "end"))
out.append(text(gx(0.5), 274, f'radius {it("r")} / {it("R")}'))
out.append(text(gx(0.5), 16, f'fraction inside radius {it("r")}'))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
