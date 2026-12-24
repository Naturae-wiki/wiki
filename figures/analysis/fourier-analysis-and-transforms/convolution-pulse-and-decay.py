"""Convolution of a box pulse with an exponential response, as a sliding overlap.

Top: input f(t') and flipped, shifted response g(t - t') at three times t; the shaded product has
area (f*g)(t). Bottom: the convolution as a function of t, with the three times marked.
Used by content/analysis/fourier-analysis-and-transforms/convolution.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/fourier-analysis-and-transforms/convolution-pulse-and-decay.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 370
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


WIDTH = 2.0                       # length of the pulse, in units of the decay time
TIMES = [(1.0, "circle"), (2.0, "square"), (3.5, "triangle")]


def result(t):
    """(f*g)(t) for f = 1 on [0, WIDTH] and g = exp(-t) for t > 0."""
    if t <= 0:
        return 0.0
    return exp(-max(t - WIDTH, 0)) - exp(-t)


def marker(kind, x, y):
    shapes = {"circle": f"M{x - 5:.1f} {y:.1f}a5 5 0 1 0 10 0a5 5 0 1 0 -10 0Z",
              "square": f"M{x - 5:.1f} {y - 5:.1f}h10v10h-10Z",
              "triangle": f"M{x:.1f} {y - 6:.1f}l6 11h-12Z"}
    path(shapes[kind], RED, 1, fill=RED)


for i, (t, kind) in enumerate(TIMES):
    x0, y0, sx, sy = 75 + i * 212, 140, 34, 74
    # Shaded product: only where the pulse is on and t' < t
    a, b = 0.0, min(t, WIDTH)
    top = [(x0 + u * sx, y0 - sy * exp(-(t - u))) for u in frange(a, b, 16)]
    path(poly(top) + f"L{x0 + b * sx:.1f} {y0}L{x0:.1f} {y0}Z", "none", 0, fill=RED, opacity="0.3")
    path(f"M{x0 - 45} {y0}H{x0 + 142}l-6 -3m6 3l-6 3")
    path(f"M{x0} {y0}V{y0 - sy}H{x0 + WIDTH * sx:.1f}V{y0}", INK, 1.5, "5 3")
    curve = [(x0 + u * sx, y0 - sy * exp(-(t - u))) for u in frange(-1.2, t, 24)]
    path(poly(curve) + f"V{y0}", BLUE, 2)
    marker(kind, x0 - 36, 28)
    text(x0 - 24, 32, f'{it("t")} = {t:g}: shaded area {result(t):.2f}', "start")
    text(x0, y0 + 16, "0")
    text(x0 + 2 * sx, y0 + 16, "2")
    text(x0 + 142, y0 + 16, it("t′"), "end")
path("M150 178h26", INK, 1.5, "5 3")
text(182, 182, f'input {it("f")}({it("t′")})', "start")
path("M330 178h26", BLUE, 2)
text(362, 182, f'flipped response {it("g")}({it("t")} − {it("t′")})', "start")


def bx(t):
    return 80 + t * 85


def by(v):
    return 330 - v * 110


path(f"M{bx(0)} 214V330H{bx(6.4):.1f}l-6 -3m6 3l-6 3")
for v in range(7):
    path(f"M{bx(v)} 330v4")
    text(bx(v), 347, v)
for v in (0, 0.5, 1):
    path(f"M{bx(0)} {by(v):.1f}h-4")
    text(bx(0) - 8, by(v) + 4, f"{v:g}", "end")
path(poly([(bx(t), by(result(t))) for t in frange(0, 6, 60)]), RED, 2)
for t, kind in TIMES:
    marker(kind, bx(t), by(result(t)))
text(bx(3.2), 365, "time t (in units of the decay time)")
text(bx(3.6), 236, f'({it("f")} ∗ {it("g")})({it("t")}): the area at every {it("t")}', "start")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
