"""Sum of two equal harmonic waves for three phase differences: 0, 2 pi / 3 and pi.

Top row: the two waves. Bottom row: their sum, whose amplitude is 2 A |cos(delta / 2)|.
Used by content/mechanics/mechanical-waves/superposition-of-waves.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/mechanical-waves/interference-phase-difference.py
"""
from math import cos, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 290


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

X0, PW, GAP = 62, 180.0, 18.0       # left edge, width and spacing of the panels (px)
UNIT = 27.0                         # pixels per amplitude A
NW, NP = 1.5, 45                    # wavelengths and points per panel
Y1, Y2 = 84, 205                    # zero lines of the two rows
CASES = [(0.0, "0", "constructive: 2" + it("A")), (2 * pi / 3, "2π/3", "partial: " + it("A")),
         (pi, "π", "destructive: 0")]


def curve(x0, y0, f, *style):
    return line([(x0 + PW * i / NP, y0 - UNIT * f(2 * pi * NW * i / NP)) for i in range(NP + 1)], *style)


for j, (d, name, result) in enumerate(CASES):
    x0 = X0 + j * (PW + GAP)
    out.append(text(x0 + PW / 2, 34, it("δ") + " = " + name))
    for y0 in (Y1, Y2):
        out.append(line([(x0, y0), (x0 + PW, y0)], INK, 0.6))
    out.append(curve(x0, Y1, sin, BLUE, 4 if d == 0 else 2.2))
    out.append(curve(x0, Y1, lambda p: sin(p + d), OCHRE, 2, "6 4"))
    out.append(curve(x0, Y2, lambda p: sin(p) + sin(p + d), RED, 2.6))
    if abs(cos(d / 2)) > 1e-9:
        a = 2 * abs(cos(d / 2))
        for s in (1, -1):
            out.append(line([(x0, Y2 - s * a * UNIT), (x0 + PW, Y2 - s * a * UNIT)], INK, 0.8, "2 3"))
    out.append(text(x0 + PW / 2, 281, result, color=RED))
for y0, vals in ((Y1, (1, 0, -1)), (Y2, (2, 1, 0, -1, -2))):
    out.append(line([(X0 - 6, y0 - UNIT * vals[0]), (X0 - 6, y0 + UNIT * vals[0])], INK, 1))
    for v in vals:
        lab = "0" if v == 0 else ("−" if v < 0 else "") + ("2" if abs(v) == 2 else "") + it("A")
        out.append(line([(X0 - 10, y0 - UNIT * v), (X0 - 6, y0 - UNIT * v)], INK, 1))
        out.append(text(X0 - 14, y0 - UNIT * v + 4, lab, "end"))
out.append(line([(150, 10), (180, 10)], BLUE, 2.2))
out.append(text(186, 14, "wave 1", "start"))
out.append(line([(270, 10), (300, 10)], OCHRE, 2, "6 4"))
out.append(text(306, 14, "wave 2", "start"))
out.append(line([(390, 10), (420, 10)], RED, 2.6))
out.append(text(426, 14, "sum", "start"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
