"""Maximum of the area x y on the line x + y = 10.

Level curves of f = x y with the constraint line. At (5, 5) a level curve touches the line and
the gradients of f and g are parallel; at (8, 2) they are not, and sliding along the line still
increases f. Gradient arrows are drawn to one common scale.
Used by content/analysis/variational-and-asymptotic-methods/lagrange-multipliers.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/variational-and-asymptotic-methods/constrained-maximum-tangent-contours.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 360
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def line(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def marker(kind, x, y, color):
    """Circle, square or triangle, so that colour is never the only cue."""
    if kind == "circle":
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{color}"/>')
    elif kind == "square":
        out.append(f'<rect x="{x - 3.8:.1f}" y="{y - 3.8:.1f}" width="7.6" height="7.6" fill="{color}"/>')
    else:
        path(f"M{x:.1f} {y - 5:.1f}l4.8 8.4h-9.6z", color, 1, "", color)


S = 27.0   # pixels per metre, the same on both axes
def px(x): return 70 + S * x
def py(y): return 322 - S * y


def arrow(x, y, vx, vy, color, dash=""):
    """Arrow from (x, y) with components (vx, vy), in plot units."""
    n = hypot(vx, vy); ux, uy = vx / n, vy / n
    x1, y1, x2, y2 = px(x), py(y), px(x + vx), py(y + vy)
    bx, by = x2 - 9 * ux, y2 + 9 * uy
    line([(x1, y1), (bx, by)], color, 2.2, dash)
    path(f"M{x2:.1f} {y2:.1f}L{bx - 4 * uy:.1f} {by - 4 * ux:.1f}L{bx + 4 * uy:.1f} {by + 4 * ux:.1f}z",
         color, 0.5, "", color)


path(f"M{px(0)} {py(11)}V{py(0)}H{px(12)}")
for v in (0, 5, 10):
    path(f"M{px(v)} {py(0)}v4M{px(0)} {py(v)}h-4")
    text(px(v), py(0) + 17, v, "middle"); text(px(0) - 8, py(v) + 4, v, "end")
text(px(12), py(0) + 17, f'{it("x")} (m)', "end"); text(px(0) - 8, py(11) + 2, f'{it("y")} (m)', "end")
for c, dash in ((16, "5 4"), (25, ""), (36, "2 3")):
    xs = [c / 10.6 + (11 - c / 10.6) * i / 40 for i in range(41)]
    line([(px(x), py(c / x)) for x in xs], BLUE, 2.2 if c == 25 else 1.4, dash)
    text(px(11) + 6, py(c / 11) + 4, f'{it("xy")} = {c} m²', "start", BLUE)
line([(px(0), py(10)), (px(10), py(0))], INK, 2.6)
K = 0.42   # common scale of the gradient arrows
for x, y in ((5, 5), (8, 2)):
    arrow(x, y, K * y, K * x, BLUE)
    arrow(x, y, K * 3.2, K * 3.2, RED, "4 3")
    marker("circle" if x == 5 else "square", px(x), py(y), INK)
text(px(5) - 10, py(5) + 16, "P", "end", INK, ' font-weight="bold"')
text(px(8) - 10, py(2) + 16, "Q", "end", INK, ' font-weight="bold"')
X = 440
path(f"M{X} 44h34", INK, 2.6); text(X + 42, 48, f'constraint {it("x")} + {it("y")} = 10 m')
arrow((X - 70) / S, (322 - 70) / S, 34 / S, 0, BLUE); text(X + 42, 74, f'∇{it("f")}, with {it("f")} = {it("xy")}', "start", BLUE)
arrow((X - 70) / S, (322 - 96) / S, 34 / S, 0, RED, "4 3"); text(X + 42, 100, f'direction of ∇{it("g")}', "start", RED)
for i, s in enumerate(("P: ∇f and ∇g are parallel,", "the level curve touches the line.", "", "Q: not parallel, so sliding",
                       "along the line changes f.")):
    text(X, 132 + 16 * i, s, "start", INK, ' font-size="11.5"')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
