"""Forces on a short piece of a curved string, with the slopes exaggerated.

The horizontal components of the two pulls cancel; the vertical ones differ because the slope
changes from one end to the other.
Used by content/mechanics/mechanical-waves/waves-on-a-string.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/mechanical-waves/string-element-forces.py
"""
from math import atan, cos, hypot, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 320


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="middle", color=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def line(pts, color=INK, width=2, dash=""):
    """Polyline through the points, given in pixels."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def arrow(x1, y1, x2, y2, color=INK, width=2, both=False):
    """Straight arrow in pixels, with a filled head (at both ends if asked)."""
    n = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n

    def head(x, y, s):
        return (f'<polygon fill="{color}" points="{x:.1f},{y:.1f} '
                f'{x - s * 9 * ux - 4 * uy:.1f},{y - s * 9 * uy + 4 * ux:.1f} '
                f'{x - s * 9 * ux + 4 * uy:.1f},{y - s * 9 * uy - 4 * ux:.1f}"/>')
    a = 7 if both else 0
    out = line([(x1 + a * ux, y1 + a * uy), (x2 - 7 * ux, y2 - 7 * uy)], color, width) + head(x2, y2, 1)
    return out + (head(x1, y1, -1) if both else "")


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

# String shape y(x) = Y2 + C (x - XV)^2 in pixels, upwards; piece between XA and XB.
C, XV, Y2 = 0.00095, 100.0, 62.0
XA, XB = 245.0, 430.0
PULL = 135.0                                  # length of the horizontal component of each pull (px)
AXIS = 278


def ys(x):
    return AXIS - (Y2 + C * (x - XV) ** 2)


def slope(x):
    return 2 * C * (x - XV)


out.append(arrow(40, AXIS, 640, AXIS, width=1))
out.append(text(634, AXIS + 18, it("x")))
out.append(line([(x, ys(x)) for x in range(50, 580, 10)], INK, 1.2))
out.append(line([(XA + i * (XB - XA) / 15, ys(XA + i * (XB - XA) / 15)) for i in range(16)], BLUE, 5))
for x, s, sub, lab in ((XA, -1, "1", it("x")), (XB, 1, "2", it("x") + " + Δ" + it("x"))):
    y, m = ys(x), slope(x)
    xe, ye = x + s * PULL, y - s * PULL * m
    out.append(line([(x, y), (x, AXIS)], INK, 0.8, "2 3"))
    out.append(text(x, AXIS + 18, lab))
    # components: horizontal, then vertical
    out.append(line([(x, y), (xe, y)], GREEN, 1.8, "6 4"))
    out.append(arrow(xe, y, xe, ye, OCHRE, 1.8))
    out.append(arrow(x, y, xe, ye, RED, 2.4))
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{INK}"/>')
    r, a = (58 if s > 0 else 84), atan(m)
    arc = [(x + s * r * cos(a * i / 6), y - s * r * sin(a * i / 6)) for i in range(7)]
    out.append(line(arc, INK, 1))
    th = it("θ") + f'<tspan font-size="11" dy="3">{sub}</tspan>'
    out.append(text(x + s * (r + 7), y - s * (r + 7) * sin(a / 2) + (4 if s > 0 else 0), th, "start" if s > 0 else "end"))
    tag = it("T") + f'<tspan font-size="11" dy="3">{sub}</tspan>'
    q = PULL * (0.8 if s > 0 else 0.36)
    out.append(text(x + s * q, y - s * q * m + 24, tag, color=RED))
xl, yl = XA - PULL, ys(XA)
out.append(text(xl, yl + PULL * slope(XA) + 18, "small pull down", color=OCHRE))
out.append(text(XB + PULL + 8, ys(XB) - 40, "large", "start", OCHRE))
out.append(text(XB + PULL + 8, ys(XB) - 25, "pull up", "start", OCHRE))
out.append(text(XA - PULL / 2, yl - 9, "horizontal part", color=GREEN))
out.append(text(XB + PULL / 2, ys(XB) + 18, "horizontal part", color=GREEN))
xm = (XA + XB) / 2
out.append(arrow(xm, ys(xm) - 12, xm, ys(xm) - 70, INK, 3))
out.append(text(xm, ys(xm) - 78, "net force up"))
out.append(text(xm, ys(xm) + 26, "mass " + it("μ") + " Δ" + it("x"), color=BLUE))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
