"""The central ideas of the Hankel and Mellin transforms.

Left: order-0 Hankel transform of a uniform disk of radius R, F0(k) = R J1(kR)/k, normalized to 1
at k = 0; its first zero is at kR = 3.83. Right: on a logarithmic axis a dilation is a shift.
Used by content/analysis/fourier-analysis-and-transforms/hankel-and-mellin-transforms.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/fourier-analysis-and-transforms/hankel-disk-and-mellin-dilation.py
"""
from math import cos, exp, log, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 290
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


Y0 = 215


def j1(x, n=200):
    """Bessel function J1 from its integral representation (midpoint rule)."""
    return sum(cos(a - x * sin(a)) for a in ((i + 0.5) * pi / n for i in range(n))) / n


def qx(q):
    return 50 + q * 21


def qy(v):
    return Y0 - v * 150


def zero(a, b):
    """First zero of J1 by bisection."""
    for _ in range(50):
        m = (a + b) / 2
        a, b = (m, b) if j1(m) > 0 else (a, m)
    return a


Z = zero(3, 4.5)

# --- Left: disk and its Hankel transform ---
path(f"M{qx(0)} {Y0}H{qx(12) + 12}l-6 -3m6 3l-6 3M{qx(0)} {Y0 + 24}V45")
path(poly([(qx(q), qy(2 * j1(q) / q if q else 1)) for q in frange(0, 12, 60)]), BLUE, 2)
out.append(f'<circle cx="{qx(Z):.1f}" cy="{Y0}" r="4.5" fill="{RED}"/>')
path(f"M{qx(Z):.1f} {Y0 - 6}V{Y0 - 52}", RED, 1, "4 3")
text(qx(Z) + 4, Y0 - 58, f'first zero, {it("kR")} = {Z:.2f}', "start", RED)
for q in (0, 2, 4, 6, 8, 10, 12):
    path(f"M{qx(q)} {Y0 - 2}v4")
    text(qx(q) + (8 if q == 0 else 0), Y0 + 32, q)
for v in (0.5, 1):
    path(f"M{qx(0)} {qy(v)}h-4")
    text(qx(0) - 8, qy(v) + 4, f"{v:g}", "end")
text(qx(6), Y0 + 56, it("kR"))
text(170, 20, "Hankel transform of a uniform disk")
text(qx(2), qy(0.82), f'{it("F")}₀({it("k")}) / {it("F")}₀(0)', "start", BLUE)


# --- Right: exp(-x) and exp(-4x) against ln x ---
def ux(u):
    return 510 + u * 27


def uy(v):
    return Y0 - v * 130


path(f"M{ux(-5) - 5} {Y0}H{ux(5) - 5:.1f}l-6 -3m6 3l-6 3M{ux(-5) - 5} {Y0}V70")
for a, color, dash in ((1, BLUE, ""), (4, RED, "6 4")):
    path(poly([(ux(u), uy(exp(-a * exp(u)))) for u in frange(-5, 3, 50)]), color, 2, dash)
y = uy(0.5)
x1, x4 = ux(log(log(2))), ux(log(log(2) / 4))
path(f"M{x1:.1f} {y:.1f}H{x4:.1f}l6 -3.5m-6 3.5l6 3.5", INK, 1.4)
text(x1 + 10, y - 6, "shift by ln 4", "start")
for u in (-4, -2, 0, 2, 4):
    path(f"M{ux(u)} {Y0}v4")
    text(ux(u), Y0 + 17, str(u).replace("-", "−"))
for v in (0, 1):
    path(f"M{ux(-5) - 5} {uy(v)}h-4")
    text(ux(-5) - 13, uy(v) + 4, v, "end")
text(ux(0), Y0 + 40, "ln x")
text(ux(0), 20, "Dilation becomes translation")
path("M405 44h26", BLUE, 2)
text(437, 48, f'{it("f")}({it("x")}) = e<tspan dy="-4" font-size="11">−x</tspan>', "start")
path("M525 44h26", RED, 2, "6 4")
text(557, 48, f'{it("f")}(4{it("x")})', "start")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
