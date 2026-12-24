"""A mass hanging from a rope wound on a massive uniform pulley.

Left: the forces on the pulley and on the hanging mass (each drawn on its own body).
Right: acceleration a/g = 1/(1 + M/2m) and rope tension T/(mg) = 1 - a/g against M/m;
markers at M/m = 4, the worked example.
Used by content/mechanics/rigid-body/fixed-axis-rotation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/rigid-body/massive-pulley.py
"""
from math import hypot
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

cx, cy, R = 120, 105, 52
out.append(circle(cx, cy, R))
out.append(dot(cx, cy) + line(cx, cy, cx - R, cy, INK, 1, "4 3") + text(cx - 26, cy + 17, it("R")))
out.append(arrow(cx, cy, cx, cy + 90, BLUE) + text(cx - 8, cy + 92, f'{it("M")}{it("g")}', BLUE, "end"))
out.append(arrow(cx, cy, cx, cy - 92, GREEN) + text(cx - 8, cy - 84, it("N"), GREEN, "end"))
xr = cx + R
out.append(line(xr, cy, xr, 232, INK, 1.2))
out.append(arrow(xr, cy, xr, cy + 42, RED, 2.6) + text(xr + 9, cy + 32, it("T"), RED, "start"))
out.append(f'<rect x="{xr - 15}" y="222" width="30" height="24" fill="#e8e1d6" stroke="{INK}" stroke-width="2"/>')
out.append(arrow(xr, 222, xr, 180, RED, 2.6) + text(xr + 9, 198, it("T"), RED, "start"))
out.append(arrow(xr, 246, xr, 292, BLUE) + text(xr + 9, 284, f'{it("m")}{it("g")}', BLUE, "start"))
out.append(text(xr + 22, 239, it("m"), INK, "start"))
out.append(arrow(xr + 52, 212, xr + 52, 254, INK, 1.6, "5 3") + text(xr + 60, 238, it("a"), INK, "start"))
arc = f"M{cx + 20} {cy - 66}A69 69 0 0 1 {cx + 63} {cy - 28}"
out.append(f'<path d="{arc}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
out.append(f'<polygon points="{cx + 67},{cy - 19} {cx + 58.5:.1f},{cy - 26} {cx + 66.5},{cy - 29.5}" fill="{INK}"/>')
out.append(text(cx + 58, cy - 56, it("α"), INK, "start"))


def gx(r):
    return 340 + r / 10 * 290


def gy(v):
    return 245 - v * 205


out.append(poly([(gx(0), gy(1.05)), (gx(0), gy(0)), (gx(10), gy(0))], INK, 1.2))
for r in range(0, 11, 2):
    out.append(line(gx(r), gy(0), gx(r), gy(0) + 4) + text(gx(r), gy(0) + 18, str(r)))
for v in (0, 0.5, 1):
    out.append(line(gx(0) - 4, gy(v), gx(0), gy(v)) + text(gx(0) - 8, gy(v) + 4, f"{v:g}", INK, "end"))
rs = [i / 4 for i in range(41)]
out.append(poly([(gx(r), gy(1 / (1 + r / 2))) for r in rs], INK, 2.4))
out.append(poly([(gx(r), gy(1 - 1 / (1 + r / 2))) for r in rs], RED, 2.4, "7 4"))
out.append(dot(gx(4), gy(1 / 3), INK, 5))
x, y = gx(4), gy(2 / 3)
out.append(f'<rect x="{x - 4.5:.1f}" y="{y - 4.5:.1f}" width="9" height="9" fill="{RED}"/>')
out.append(text(gx(4), gy(1 / 3) + 22, "1/3") + text(gx(4), gy(2 / 3) - 12, "2/3", RED))
out.append(text(gx(7.6), gy(0.21) + 20, f'{it("a")}/{it("g")}'))
out.append(text(gx(7.6), gy(0.79) - 12, f'{it("T")}/({it("m")}{it("g")})', RED))
out.append(text(gx(5), 284, f'pulley mass / hanging mass, {it("M")}/{it("m")}'))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
