"""The bracket {f, H} as the rate of change of f along the flow of H (units m = k = 1).

Left: the orbit H = 1/2 (solid circle) crossing the level curves of f = q p (dashed hyperbolas).
Right: f along the orbit q = sin t, p = cos t, whose slope is {f, H} = p^2 - q^2.
Used by content/mechanics/hamiltonian-mechanics/poisson-brackets.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, hypot, pi, sin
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


CX, CY, R = 160, 165, 100
arrow(CX - 145, CY, CX + 148, CY, width=1)
arrow(CX, 310, CX, 12, width=1)
for c in (0.2, 0.5):
    for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        lo = c / 1.3
        pts = [lo * (1.3 / lo) ** (i / 14) for i in range(15)]
        line([(CX + sx * R * q, CY - sy * R * c / q) for q in pts], RED, 1.2, "5 4")
out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
for a in (pi / 8, 5 * pi / 8, 9 * pi / 8, 13 * pi / 8):   # direction of motion: clockwise
    q, p = sin(a), cos(a)
    arrow(CX + R * q - 4 * p, CY - R * p - 4 * q, CX + R * q + 6 * p, CY - R * p + 6 * q, BLUE, 2)
POINTS = (("A", 0, -15, -6), ("B", pi / 4, 9, -7), ("C", pi / 2, 7, 16))
for name, a, dx, dy in POINTS:
    dot(CX + R * sin(a), CY - R * cos(a), INK, 4.5)
    text(CX + R * sin(a) + dx, CY - R * cos(a) + dy, name, extra=' font-weight="bold"')
text(CX + 146, CY + 17, it("q"), anchor="end")
text(CX - 7, 20, it("p"), anchor="end")
text(CX + 133, CY - 12, f'{it("f")} = 0.2', RED)
text(CX + 133, CY - 36, f'{it("f")} = 0.5', RED)
text(CX - 60, CY - 122, f'{it("f")} = −0.5', RED, "end")
text(CX + 6, CY + 19, f'{it("H")} = 1/2', BLUE)

TX, TW, S = 375, 255, 170       # time axis from 0 to pi; pixels per unit of f


def tx(t):
    return TX + TW * t / pi


arrow(TX, CY, TX + TW + 20, CY, width=1)
arrow(TX, 300, TX, 25, width=1)
line([(tx(pi * i / 40), CY - S * sin(2 * pi * i / 40) / 2) for i in range(41)], RED, 2.2, "7 4")
for name, a, *_ in POINTS:
    f, rate = sin(a) * cos(a), cos(a) ** 2 - sin(a) ** 2
    h = 0.33
    line([(tx(a - h * (a > 0)), CY - S * (f - h * rate * (a > 0))),
          (tx(a + h), CY - S * (f + h * rate))], INK, 2)
    dot(tx(a), CY - S * f, INK, 4.5)
text(tx(0) + 8, CY + 40, f'A: {{{it("f")}, {it("H")}}} = 1')
text(tx(pi / 4), CY - S / 2 - 10, f'B: {{{it("f")}, {it("H")}}} = 0', anchor="middle")
text(tx(pi / 2) + 12, CY - 10, f'C: {{{it("f")}, {it("H")}}} = −1')
text(TX - 7, 32, f'{it("f")} = {it("qp")}', RED, "end")
text(TX + TW + 18, CY + 16, it("t"), anchor="end")
for s, a in (("π/4", pi / 4), ("π/2", pi / 2), ("π", pi)):
    line([(tx(a), CY - 3), (tx(a), CY + 3)], INK, 1)
    text(tx(a) - (6 if a > 1 else 0), CY + (17 if a < 3 else -8), s, anchor="end" if a > 1 else "middle")
for f in (0.5, -0.5):
    line([(TX - 4, CY - S * f), (TX, CY - S * f)], INK, 1)
    text(TX - 7, CY - S * f + 4, f"{f}".replace("-", "−"), anchor="end")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
