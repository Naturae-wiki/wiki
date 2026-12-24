"""A harmonic wave on a string and its energy density at the same instant.

Top: displacement, with the transverse velocity of the string at some points. Bottom: the energy
per unit length, in units of mu omega^2 A^2, which is largest where the string crosses its rest
position and zero at crests and troughs.
Used by content/mechanics/mechanical-waves/energy-transport-by-waves.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/mechanical-waves/wave-energy-density.py
"""
from math import cos, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 350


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

X0, LAM, NW = 80, 250.0, 2                 # left edge, wavelength (px), wavelengths drawn
Y1, AMP = 85, 36.0                         # rest line and amplitude of the string (px)
Y2, UU = 300, 92.0                         # zero line of the energy plot, px per mu omega^2 A^2
N = 112


def xs(p):
    return X0 + LAM * p / (2 * pi)


phases = [2 * pi * NW * i / N for i in range(N + 1)]
for k in range(4):                         # crests and troughs
    x = xs(pi / 2 + k * pi)
    for a, b in ((Y1 - AMP if k % 2 == 0 else Y1 + AMP, 152), (176, Y2)):   # gap for the label
        out.append(line([(x, a), (x, b)], INK, 0.8, "2 4"))
out.append(line([(X0, Y1), (X0 + NW * LAM, Y1)], INK, 0.6))
out.append(line([(xs(p), Y1 - AMP * sin(p)) for p in phases], BLUE, 2.4))
for k in range(12):                        # y = A sin(kx - wt): velocity is -A w cos(phase)
    p = pi / 6 + k * pi / 3
    if abs(cos(p)) > 0.1:
        y = Y1 - AMP * sin(p)
        out.append(arrow(xs(p), y, xs(p), y + 34 * cos(p), OCHRE, 1.8))
out.append(arrow(X0 + NW * LAM - 70, 20, X0 + NW * LAM - 20, 20))
out.append(text(X0 + NW * LAM - 14, 24, it("v"), "start"))
out.append(text(X0 - 10, Y1 + 4, it("y") + " = 0", "end"))
out.append(text(X0, 24, "string, with the velocity of its points (arrows)", "start"))
poly = " ".join(f"{xs(p):.1f},{Y2 - UU * cos(p) ** 2:.1f}" for p in phases)
out.append(f'<polygon points="{X0},{Y2} {poly} {X0 + NW * LAM:.1f},{Y2}" fill="{RED}" fill-opacity="0.14"/>')
out.append(line([(xs(p), Y2 - UU * cos(p) ** 2) for p in phases], RED, 2.4))
out.append(line([(xs(p), Y2 - UU * cos(p) ** 2 / 2) for p in phases], GREEN, 1.8, "6 4"))
out.append(line([(X0, Y2 - UU / 2), (X0 + NW * LAM, Y2 - UU / 2)], INK, 1, "1 3"))
out.append(line([(X0, Y2 - UU - 8), (X0, Y2), (X0 + NW * LAM, Y2)], INK, 1))
for v, lab in ((0, "0"), (0.5, "½"), (1, "1")):
    out.append(line([(X0 - 5, Y2 - UU * v), (X0, Y2 - UU * v)], INK, 1))
    out.append(text(X0 - 10, Y2 - UU * v + 4, lab, "end"))
out.append(text(X0 + NW * LAM + 8, Y2 - UU / 2 + 4, "average", "start"))
out.append(text(X0 + 10, 168, "energy per unit length, in units of " + it("μω") + "²" + it("A") + "²", "start"))
out.append(line([(X0 + 50, 335), (X0 + 80, 335)], RED, 2.4))
out.append(text(X0 + 88, 339, "total", "start"))
out.append(line([(X0 + 170, 335), (X0 + 200, 335)], GREEN, 1.8, "6 4"))
out.append(text(X0 + 208, 339, "kinetic part = potential part", "start"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
