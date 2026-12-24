"""Three Gaussians and their Fourier transforms, in the convention fhat(k) = integral f(x) e^(-ikx) dx.

Left: f(x) = exp(-x^2 / (2 sigma^2)) for sigma = 0.5, 1 and 2. Right: fhat(k) =
sigma sqrt(2 pi) exp(-sigma^2 k^2 / 2). The narrowest function has the widest, lowest transform;
fhat(0) equals the area under f. The transform is also checked against a direct numerical
integral of f (midpoint rule) before plotting.
Used by content/analysis/fourier-analysis-and-transforms/fourier-transform.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/fourier-analysis-and-transforms/gaussian-transform-pairs.py
"""
from math import cos, exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 290
Y0, Y1 = 240, 30                    # pixel rows of the bottom and top of both plots
XL, XR = (50, 300), (370, 640)      # pixel columns spanned by the left and right plots
XMAX, KMAX, FMAX = 5.0, 5.0, 5.4    # ranges: |x| <= XMAX, |k| <= KMAX, fhat up to FMAX
CASES = [(0.5, RED, ""), (1.0, BLUE, "7 4"), (2.0, GREEN, "2 3")]  # sigma, colour, dash


def f(x, s):
    return exp(-x * x / (2 * s * s))


def fhat(k, s):
    return s * sqrt(2 * pi) * exp(-s * s * k * k / 2)


def fhat_numeric(k, s, n=4000, L=30.0):
    """Direct integral of f(x) cos(kx) over [-L, L] (f is even, so the sine part vanishes)."""
    h = 2 * L / n
    return sum(f(-L + (i + 0.5) * h, s) * cos(k * (-L + (i + 0.5) * h)) for i in range(n)) * h


for s, *_ in CASES:
    for k in (0.0, 0.7, 1.9):
        assert abs(fhat_numeric(k, s) - fhat(k, s)) < 1e-9


def col(u, umax, xs):
    return round(xs[0] + (u + umax) / (2 * umax) * (xs[1] - xs[0]))


def row(v, vmax):
    return round(Y0 - v / vmax * (Y0 - Y1))


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def curve(fun, umax, vmax, xs, n=120):
    pts = []
    for i in range(n + 1):
        u = -umax + 2 * umax * i / n
        p = f"{col(u, umax, xs)},{row(fun(u), vmax)}"
        if not pts or pts[-1] != p:
            pts.append(p)
    return " ".join(pts)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">',
       f'<g fill="none" stroke="{INK}">']
for xs, umax, vmax, vt in [(XL, XMAX, 1.08, (0, 1)), (XR, KMAX, FMAX, (0, 1, 2, 3, 4, 5))]:
    xc = col(0, umax, xs)
    t = "".join(f"M{col(u, umax, xs)} {Y0}v4" for u in range(-int(umax), int(umax) + 1))
    t += "".join(f"M{xs[0]} {row(v, vmax)}h-4" for v in vt)
    out.append(f'<path d="M{xs[0]} {Y1}V{Y0}H{xs[1]}{t}"/>')
    out.append(f'<path d="M{xc} {Y0}V{Y1}" stroke-width="0.5" stroke-dasharray="2 3"/>')
for s, c, d in CASES:
    st = f' stroke-dasharray="{d}"' if d else ""
    out.append(f'<polyline points="{curve(lambda x: f(x, s), XMAX, 1.08, XL)}" stroke="{c}" '
               f'stroke-width="1.8"{st}/>')
    out.append(f'<polyline points="{curve(lambda k: fhat(k, s), KMAX, FMAX, XR)}" stroke="{c}" '
               f'stroke-width="1.8"{st}/>')
out.append("</g>")
out.append('<g text-anchor="middle">')
for xs, umax in [(XL, XMAX), (XR, KMAX)]:
    for u in range(-int(umax), int(umax) + 1, 1):
        if u % 2 == 0:
            lab = str(u).replace("-", "−")
            out.append(f'<text x="{col(u, umax, xs)}" y="{Y0 + 17}">{lab}</text>')
out.append("</g>")
# Axis titles start-anchored: cairosvg misplaces italic tspans in centred text.
out.append(f'<text x="{(XL[0] + XL[1]) // 2 - 32}" y="{Y0 + 38}">position {it("x")}</text>')
out.append(f'<text x="{(XR[0] + XR[1]) // 2 - 44}" y="{Y0 + 38}">wavenumber {it("k")}</text>')
out.append(f'<text x="{(XL[0] + XL[1]) // 2 - 44}" y="16">function {it("f")}({it("x")})</text>')
out.append(f'<text x="{(XR[0] + XR[1]) // 2 - 48}" y="16">transform f̂({it("k")})</text>')
out.append('<g text-anchor="end">')
for v in (0, 1):
    out.append(f'<text x="{XL[0] - 7}" y="{row(v, 1.08) + 4}">{v}</text>')
for v in range(6):
    out.append(f'<text x="{XR[0] - 7}" y="{row(v, FMAX) + 4}">{v}</text>')
out.append("</g>")
# legend in the upper right corner of the right plot, clear of the curves
for i, (s, c, d) in enumerate(CASES):
    y = 52 + 18 * i
    st = f' stroke-dasharray="{d}"' if d else ""
    out.append(f'<path d="M{XR[1] - 112} {y}h28" stroke="{c}" stroke-width="1.8" fill="none"{st}/>')
    out.append(f'<text x="{XR[1] - 78}" y="{y + 4}">{it("σ")} = {s:g}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
