"""Hamilton's equations as a flow in the phase plane, for the oscillator m = 1 kg, k = 4 N/m.

Left: level curves of H in the scaled variables q/A and p/(m omega A), with the gradient of H
(dashed) and the velocity of the state point (solid), which is the gradient turned by 90 degrees.
Right: q and p along the outer curve against time, with the starting point and the quarter period.
Used by content/mechanics/hamiltonian-mechanics/hamiltons-equations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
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


CX, CY, R = 165, 160, 105       # centre and pixel length of one unit, left plot
L = 28                          # pixel length of the arrows on the unit circle


def px(q):
    return CX + R * q


def py(p):
    return CY - R * p


arrow(CX - 145, CY, CX + 147, CY, width=1)
arrow(CX, 305, CX, 12, width=1)
for r in (1 / 3, 2 / 3, 1):
    out.append(f'<circle cx="{CX}" cy="{CY}" r="{R * r:.1f}" fill="none" stroke="{INK}" '
               f'stroke-width="{2 if r == 1 else 1}"/>')
for r in (2 / 3, 1):
    for k in range(8):
        a = -(k + 0.5) * pi / 4
        q, p = r * cos(a), r * sin(a)
        # scaled equations: dq/d(omega t) = p, dp/d(omega t) = -q
        arrow(px(q), py(p), px(q) + L * p, py(p) + L * q, BLUE, 2)
q, p = cos(3 * pi / 8), sin(3 * pi / 8)
arrow(px(q), py(p), px(q) + 36 * q, py(p) - 36 * p, RED, 1.6, "4 3")
text(px(q) + 20, py(p) - 26, f'gradient of {it("H")}', RED)
text(px(q) + 38, py(p) + 4, "flow", BLUE)
dot(px(1), py(0), OCHRE, 5)
text(px(1) + 8, py(0) + 17, "start", OCHRE)
text(CX + 146, CY - 8, f'{it("q")}/{it("A")}', anchor="end")
text(CX - 8, 18, f'{it("p")}/({it("mωA")})', anchor="end")

TX, TW = 385, 250               # time axis, one period wide
arrow(TX, CY, TX + TW + 18, CY, width=1)
arrow(TX, 290, TX, 25, width=1)
line([(TX + TW * i / 48, CY - R * cos(2 * pi * i / 48)) for i in range(49)], INK, 2.2)
line([(TX + TW * i / 48, CY + R * sin(2 * pi * i / 48)) for i in range(49)], RED, 2.2, "7 4")
dot(TX, CY - R, OCHRE, 5)
for k, s in ((1, "T/4"), (2, "T/2"), (4, "T")):
    x = TX + TW * k / 4
    line([(x, CY - 3), (x, CY + 3)], INK, 1)
    text(x + (5 if k < 4 else 0), CY + (17 if k > 1 else -8), it(s),
         anchor="start" if k < 4 else "middle")
text(TX + TW + 16, CY - 8, it("t"), anchor="end")
text(TX - 7, CY - R + 4, "1", anchor="end")
text(TX - 7, CY + R + 4, "−1", anchor="end")
text(TX + 32, CY - R + 8, f'{it("q")}/{it("A")}')
text(TX + 0.75 * TW, CY - R - 10, f'{it("p")}/({it("mωA")})', RED, "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
