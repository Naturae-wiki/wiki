"""The mean-value property of harmonic functions, and how a source breaks it.

Left: level lines of phi = x^2 - y^2 with a circle of radius R about the origin. Right: values met
going round the circle, for phi = x^2 - y^2 (harmonic) and for x^2 + y^2 (Laplacian 4).

Used by content/differential-equations/partial-differential-equations/laplace-and-poisson-equations.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/partial-differential-equations/harmonic-mean-value.py
"""
from math import asinh, cos, cosh, radians, sinh, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 316
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    """Text rotated to read upwards, for the vertical axis."""
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none", extra=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{da}{extra}/>')


def line(pts, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


CX, CY, S = 160, 158, 74        # centre and scale (pixels per R) of the left plot
LIM = 1.6
sx = lambda x: CX + S * x
sy = lambda y: CY - S * y
path(f"M{sx(-LIM):.1f} {sy(LIM):.1f}h{2 * LIM * S:.1f}v{2 * LIM * S:.1f}h{-2 * LIM * S:.1f}z", INK, 0.8)
for c in (0.4, 1.0, 1.8):
    smax = asinh(sqrt((LIM ** 2 - c) / c))       # x = sqrt(c) cosh s, y = sqrt(c) sinh s
    pts = [(sqrt(c) * cosh(s), sqrt(c) * sinh(s)) for s in (smax * (i / 10 - 1) for i in range(21))]
    for s in (1, -1):
        line([(sx(s * x), sy(y)) for x, y in pts], RED, 1.3)
        line([(sx(y), sy(s * x)) for x, y in pts], BLUE, 1.3, "5 3")
line([(sx(-LIM), sy(-LIM)), (sx(LIM), sy(LIM))], INK, 1, "2 3")
line([(sx(-LIM), sy(LIM)), (sx(LIM), sy(-LIM))], INK, 1, "2 3")
out.append(f'<circle cx="{CX}" cy="{CY}" r="{S}" fill="none" stroke="{GREEN}" stroke-width="3"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="4.5" fill="{INK}"/>')
B = ' font-size="17" font-weight="bold"'
for x, y, s, col in ((0.5, 0, "+", RED), (-0.5, 0, "+", RED), (0, 0.5, "−", BLUE), (0, -0.5, "−", BLUE)):
    text(sx(x), sy(y) + 6, s, color=col, extra=B)
text(CX, 24, f"level lines of x² − y²")
text(CX, 296, "centre value 0 = mean over the circle")

# --- Right: values along the circle ---
px = lambda th: 372 + 262 * th / 360
py = lambda v: 158 - 88 * v
path(f"M{px(0):.1f} {py(1.25):.1f}V{py(-1.25):.1f}H{px(360):.1f}")
path("".join(f"M{px(t):.1f} {py(-1.25):.1f}v4" for t in range(0, 361, 90))
     + "".join(f"M{px(0):.1f} {py(v):.1f}h-4" for v in (-1, 0, 1)))
for t in range(0, 361, 90):
    text(px(t), py(-1.25) + 17, f"{t}°")
for v, s in ((-1, "−1"), (0, "0"), (1, "1")):
    text(px(0) - 7, py(v) + 4, s, "end")
line([(px(t), py(cos(2 * radians(t)))) for t in range(0, 361, 6)], GREEN, 2.4)
line([(px(0), py(1)), (px(360), py(1))], OCHRE, 2.4, "8 4")
line([(px(0), py(0)), (px(360), py(0))], INK, 1, "2 3")
text(px(180), py(1) - 9, f"x² + y²: mean 1, centre 0", color=OCHRE)
text(px(180), py(-0.62), f"x² − y²:", color=GREEN)
text(px(180), py(-0.62) + 16, "mean 0,", color=GREEN)
text(px(180), py(-0.62) + 32, "centre 0", color=GREEN)
text(503, 24, "values met going round the circle")
text(503, 306, f"angle θ round the circle")
vtext(334, 158, f"value / R²")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
