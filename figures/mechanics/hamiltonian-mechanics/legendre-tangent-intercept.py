"""The Legendre transform read off tangent lines, for f(x) = exp(x) and g(p) = p ln p - p.

Left: at x = 1.5 the tangent has slope p; the gap between the line p x and the curve is g(p), and
the tangent meets the vertical axis at -g(p). Right: the same relation with the roles exchanged:
the tangent to g has slope x and meets the vertical axis at -f(x).
Used by content/mechanics/hamiltonian-mechanics/legendre-transform.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import exp, hypot, log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def line(points, color=INK, width=1.5, dash="", fill="none", close=False, opacity=1):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + ("Z" if close else "")
    extra = (f' stroke-dasharray="{dash}"' if dash else "") + (
        f' fill-opacity="{opacity}"' if opacity != 1 else "")
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def arrow(x0, y0, x1, y1, color=INK, width=1.5, dash=""):
    """Straight arrow in pixels, head at (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    line([(x0, y0), (x1 - 7 * ux, y1 - 7 * uy)], color, width, dash)
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 4 * uy:.1f} {by + 4 * ux:.1f}'
               f'L{bx + 4 * uy:.1f} {by - 4 * ux:.1f}Z" fill="{color}"/>')


def dot(x, y, color=INK, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


X = 1.5
P = exp(X)
F = exp(X)
G = P * X - F


def g(p):
    return p * log(p) - p if p > 0 else 0.0


def lx(x):
    return 60 + x / 2 * 235


def ly(y):
    return 206 - y / 7.6 * 180


def rx(p):
    return 400 + p / 7 * 235


def ry(y):
    return 170 - y / 7.6 * 145


# Left: f and its tangent
arrow(60, 312, 60, 18, width=1)
arrow(60, ly(0), 312, ly(0), width=1)
line([(lx(i / 20), ly(exp(i / 20))) for i in range(41)], INK, 2.2)
line([(lx(x), ly(P * x - G)) for x in (0, 1.95)], RED, 1.6, "7 4")
line([(lx(x), ly(P * x)) for x in (0, 1.68)], BLUE, 1.6, "2 4")
arrow(lx(X), ly(F), lx(X), ly(P * X), GREEN, 2)
arrow(lx(0), ly(0), lx(0), ly(-G), GREEN, 2)
line([(lx(X), ly(F)), (lx(X), ly(0))], INK, 1, "2 3")
dot(lx(X), ly(F))
text(lx(X), ly(0) + 16, it("x"), anchor="middle")
text(lx(X) - 6, ly(4.5), f'{it("g")}({it("p")})', GREEN, "end")
text(lx(0) - 7, ly(-1.05), f'{it("g")}({it("p")})', GREEN, "end")
text(lx(0) - 7, ly(-G) + 5, f'−{it("g")}', RED, "end")
text(lx(0.06), ly(2.2), f'{it("f")}({it("x")})')
text(lx(0.82), ly(5.1), f'line {it("p")}{it("x")}', BLUE, "end")
text(lx(0.4), ly(-2.3), f'tangent, slope {it("p")}', RED)
text(306, ly(0) + 16, it("x"), anchor="end")

# Right: g and its tangent
arrow(400, 312, 400, 18, width=1)
arrow(400, ry(0), 650, ry(0), width=1)
line([(rx(i / 8), ry(g(i / 8))) for i in range(57)], INK, 2.2)
line([(rx(p), ry(X * p - F)) for p in (0, 6.9)], RED, 1.6, "7 4")
arrow(rx(0), ry(0), rx(0), ry(-F), OCHRE, 2)
line([(rx(P), ry(G)), (rx(P), ry(0))], INK, 1, "2 3")
dot(rx(P), ry(G))
text(rx(P), ry(0) + 16, it("p"), anchor="middle")
text(rx(0) - 7, ry(-F) + 5, f'−{it("f")}', RED, "end")
text(rx(0) + 7, ry(-3.1), f'{it("f")}({it("x")})', OCHRE)
text(rx(4.9), ry(5.1), f'{it("g")}({it("p")})', anchor="end")
text(rx(2.2), ry(-2.7), f'tangent, slope {it("x")}', RED)
text(648, ry(0) + 16, it("p"), anchor="end")
print("x", X, "p", P, "f", F, "g", G)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
