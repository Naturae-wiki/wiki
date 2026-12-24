"""Contact force against compression in a simple model of an inelastic impact.

Loading follows a spring of stiffness k; unloading follows a stiffer line k / e^2, so that the
work given back (area under the unloading line) is e^2 times the work stored. Drawn for e = 0.8.
Used by content/mechanics/newtonian-dynamics/coefficient-of-restitution.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/restitution-force-loop.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 660, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def line(d, color=INK, w=1.5, dash="", fill="none"):
    """SVG path."""
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}"{style}/>')


def text(x, y, s, color=INK, anchor="start", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def poly(points):
    """Path through a list of pixel points."""
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)


def arrow(x0, y0, x1, y1, color=INK, w=2, dash=""):
    """Straight arrow from (x0, y0) to (x1, y1), in pixels."""
    a = atan2(y1 - y0, x1 - x0)
    c, s = cos(a), sin(a)
    line(f"M{x0:.1f} {y0:.1f}L{x1 - 7 * c:.1f} {y1 - 7 * s:.1f}", color, w, dash)
    out.append(f'<polygon points="{x1:.1f},{y1:.1f} {x1 - 9 * c + 4 * s:.1f},{y1 - 9 * s - 4 * c:.1f} '
               f'{x1 - 9 * c - 4 * s:.1f},{y1 - 9 * s + 4 * c:.1f}" fill="{color}"/>')

E = 0.8
X0, X1, Y0, Y1 = 70, 430, 256, 26      # plot area; compression and force both run from 0 to 1.1
REST = 1 - E * E                       # compression left when the force vanishes, in units of the maximum


def px(x):
    return X0 + x / 1.1 * (X1 - X0)


def py(f):
    return Y0 - f / 1.1 * (Y0 - Y1)


tri = poly([(px(0), py(0)), (px(1), py(1)), (px(REST), py(0))]) + "Z"
line(tri, "none", 0, fill="#e8cfc9")
tri = poly([(px(REST), py(0)), (px(1), py(1)), (px(1), py(0))]) + "Z"
line(tri, "none", 0, fill="#d3dfe8")
line(f"M{X0} {Y1}V{Y0}H{X1}")
line(f"M{px(1):.1f} {py(0):.1f}V{py(1):.1f}", INK, 1, "3 3")
arrow(px(0), py(0), px(0.55), py(0.55), RED, 2.2)
line(poly([(px(0.5), py(0.5)), (px(1), py(1))]), RED, 2.2)
mid = (REST + 1) / 2
arrow(px(1), py(1), px(mid), py(0.5), BLUE, 2.2, "7 4")
line(poly([(px(mid), py(0.5)), (px(REST), py(0))]), BLUE, 2.2, "7 4")
text(px(0.47), py(0.6), "loading", RED, "end")
text(px(0.86), py(0.3), "energy", BLUE, "middle")
text(px(0.86), py(0.3) + 15, "returned", BLUE, "middle")
text(px(0.36), py(0.17), "energy", RED, "middle")
text(px(0.36), py(0.17) + 15, "lost", RED, "middle")
text(px(REST), Y0 + 17, f"{REST:.2f}", INK, "middle")
text(px(1), Y0 + 17, "1", INK, "middle")
text(px(0), Y0 + 17, "0", INK, "middle")
text((X0 + X1) / 2, Y0 + 40, "compression / largest compression", INK, "middle")
text(0, 0, "contact force", INK, "middle", f' transform="translate(48 {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
# bars: the energy balance
bx, bw = 500, 60
top = 60
full = Y0 - top
out.append(f'<rect x="{bx}" y="{Y0 - full * E * E:.1f}" width="{bw}" height="{full * E * E:.1f}" fill="#d3dfe8" stroke="{BLUE}"/>')
out.append(f'<rect x="{bx}" y="{top}" width="{bw}" height="{full * (1 - E * E):.1f}" fill="#e8cfc9" stroke="{RED}"/>')
text(bx + bw / 2, 26, "energy stored at", INK, "middle")
text(bx + bw / 2, 42, "largest compression", INK, "middle")
text(bx + bw + 8, top + full * (1 - E * E) / 2 + 4, f"lost: {100 * (1 - E * E):.0f}%", RED)
text(bx + bw + 8, Y0 - full * E * E / 2 + 4, f"back: {100 * E * E:.0f}%", BLUE)
text(bx + bw / 2, Y0 + 17, f"e = {E}", INK, "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
