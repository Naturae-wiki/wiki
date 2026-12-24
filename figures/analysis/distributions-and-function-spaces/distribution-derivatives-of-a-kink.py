"""A kinked function, its derivative and its second derivative, as distributions.

Three panels: |x|, sgn(x) and 2 delta(x), each with the test function phi(x) = exp(-x^2)
against which it is evaluated. The number under each panel is the pairing with phi, by quadrature.
Used by content/analysis/distributions-and-function-spaces/tempered-distributions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/distributions-and-function-spaces/distribution-derivatives-of-a-kink.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 270
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none", opacity=""):
    """Stroked path; dash and opacity are optional."""
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    opacity = f' fill-opacity="{opacity}"' if opacity else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dash}{opacity}/>')


def poly(points):
    """Pixel points -> path data."""
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)


def frange(a, b, n):
    return [a + (b - a) * i / n for i in range(n + 1)]


def num(v):
    """Number as a label, with a real minus sign."""
    return f"{v:g}".replace("-", "−")


Y0, SX, SY = 165, 42, 48      # pixel row of zero, pixels per unit of x and of the function
CENTRES = (115, 330, 545)


def phi(x):
    return exp(-x * x)


def pairing(f, n=40000, a=8.0):
    """Midpoint rule for the integral of f * phi over (-a, a)."""
    h = 2 * a / n
    return sum(f(-a + (i + 0.5) * h) * phi(-a + (i + 0.5) * h) for i in range(n)) * h


def sgn(x):
    return (x > 0) - (x < 0)


VALUES = (pairing(abs), pairing(sgn), 2 * phi(0))
TITLES = ("T = |x|", "T′ = sgn x", "T″ = 2δ(x)")
for i, (c, value, title) in enumerate(zip(CENTRES, VALUES, TITLES)):
    path(f"M{c - 95} {Y0}H{c + 97}l-6 -3m6 3l-6 3M{c} {Y0 + 52}V38")
    path(poly([(c + SX * x, Y0 - SY * phi(x)) for x in frange(-2.1, 2.1, 42)]), BLUE, 2, "6 4")
    if i == 0:
        path(poly([(c - 2.1 * SX, Y0 - 2.1 * SY), (c, Y0), (c + 2.1 * SX, Y0 - 2.1 * SY)]), RED, 2.5)
    elif i == 1:
        path(f"M{c - 2.1 * SX:.1f} {Y0 + SY}H{c}M{c} {Y0 - SY}H{c + 2.1 * SX:.1f}", RED, 2.5)
    else:
        path(f"M{c - 2.1 * SX:.1f} {Y0}H{c}V{Y0 - 2 * SY}l-5 9m5 -9l5 9M{c} {Y0}H{c + 2.1 * SX:.1f}", RED, 2.5)
        text(c + 9, Y0 - 2 * SY + 12, "area 2", "start", RED)
    text(c, 20, title, color=RED, extra=' font-size="14"')
    text(c + 95, Y0 + 17, it("x"))
    text(c + 50, Y0 - 25 if i != 1 else Y0 - 20, it("φ"), "start", BLUE)
    text(c, 248, f"paired with φ: {num(round(value, 3) + 0.0)}")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
