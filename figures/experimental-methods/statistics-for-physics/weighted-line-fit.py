"""Weighted straight-line fit to five force-extension points, and its residuals.

Left: the data of the page's example (force in N against extension in cm, illustrative numbers)
with the least squares line y = a + b x. Right: the residuals y - (a + b x) on a magnified scale,
with the error bars of the points and the band of plus or minus one standard deviation of the
fitted line, sqrt(var a + x^2 var b + 2 x cov(a, b)), narrowest at the weighted mean of x.
Used by content/experimental-methods/statistics-for-physics/least-squares-fitting.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/statistics-for-physics/weighted-line-fit.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 330
X = [1, 2, 3, 4, 5]
Y = [0.62, 1.08, 1.45, 2.07, 2.38]
SIG = [0.05, 0.05, 0.05, 0.05, 0.10]
w = [1 / s**2 for s in SIG]
S = sum(w)
SX = sum(p * x for p, x in zip(w, X))
SY = sum(p * y for p, y in zip(w, Y))
SXX = sum(p * x * x for p, x in zip(w, X))
SXY = sum(p * x * y for p, x, y in zip(w, X, Y))
D = S * SXX - SX**2
A, B = (SXX * SY - SX * SXY) / D, (S * SXY - SX * SY) / D
TOP, BOT = 40, 275


def band(x):
    """Standard deviation of the fitted line at x."""
    return sqrt((SXX - 2 * x * SX + x * x * S) / D)


def lx(x):
    return 60 + x / 6 * 250


def ly(y):
    return BOT - y / 3 * (BOT - TOP)


def rx(x):
    return 410 + x / 6 * 250


def ry(r):
    return (TOP + BOT) / 2 - r / 0.2 * (BOT - TOP) / 2


def text(x, y, s, anchor="middle", color=INK, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def bar(x, y0, y1, color=INK):
    return (f'<path d="M{x:.1f} {y0:.1f}V{y1:.1f}M{x - 4:.1f} {y0:.1f}h8M{x - 4:.1f} {y1:.1f}h8" '
            f'stroke="{color}" fill="none" stroke-width="1.5"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
xs = [i / 10 for i in range(61)]
pts = [f"{rx(x):.1f},{ry(band(x)):.1f}" for x in xs]
pts += [f"{rx(x):.1f},{ry(-band(x)):.1f}" for x in reversed(xs)]
out.append(f'<polygon points="{" ".join(pts)}" fill="{BLUE}" fill-opacity="0.18" stroke="{BLUE}" '
           f'stroke-dasharray="4 3"/>')
out.append(f'<path d="M60 {TOP}V{BOT}H310M410 {TOP}V{BOT}H660" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{lx(0):.1f} {ly(A):.1f}L{lx(6):.1f} {ly(A + 6 * B):.1f}M410 {ry(0):.1f}H660" '
           f'stroke="{BLUE}" stroke-width="2"/>')
for x in range(7):
    for f in (lx, rx):
        out.append(f'<path d="M{f(x):.1f} {BOT}v4" stroke="{INK}"/>' + text(f(x), BOT + 19, x))
for y in range(4):
    out.append(f'<path d="M60 {ly(y):.1f}h-4" stroke="{INK}"/>' + text(52, ly(y) + 5, y, "end"))
for r in (-0.2, -0.1, 0, 0.1, 0.2):
    lab = f"{r:.1f}".replace("-", "−")
    out.append(f'<path d="M410 {ry(r):.1f}h-4" stroke="{INK}"/>' + text(402, ry(r) + 5, lab, "end"))
for x, y, s in zip(X, Y, SIG):
    r = y - A - B * x
    out.append(bar(lx(x), ly(y - s), ly(y + s)) + bar(rx(x), ry(r - s), ry(r + s)))
    out.append(f'<circle cx="{lx(x):.1f}" cy="{ly(y):.1f}" r="4" fill="{RED}"/>'
               f'<circle cx="{rx(x):.1f}" cy="{ry(r):.1f}" r="4.5" fill="{RED}"/>')
xbar = SX / S
out.append(f'<path d="M{rx(xbar):.1f} {ry(-0.155):.1f}V{ry(-band(xbar)) + 3:.1f}" stroke="{BLUE}"/>')
out.append(text(rx(xbar), ry(-0.155) + 15, "narrowest at the mean x", color=BLUE))
out.append(text(80, 62, f"y = {A:.3f} + {B:.3f} x", "start", BLUE))
out.append(text(185, 20, "Data and fitted line") + text(535, 20, "Residuals, magnified"))
for c in (185, 535):
    out.append(text(c, BOT + 42, "extension x (cm)"))
for c, s in ((22, "force y (N)"), (362, "residual (N)")):
    out.append(f'<text transform="translate({c} {(TOP + BOT) / 2}) rotate(-90)" '
               f'text-anchor="middle">{s}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
