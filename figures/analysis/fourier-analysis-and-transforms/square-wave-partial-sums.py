"""Partial sums of the square wave f = +1 on (0, T/2), -1 on (T/2, T), over one period.

The square wave (thick ink) and its Fourier partial sums with odd harmonics up to N = 1, 5 and 25,
S_N(t) = (4/pi) sum_{n odd <= N} sin(2 pi n t / T) / n. A dotted line marks the Gibbs limit
(2/pi) Si(pi) = 1.179, which the first peak approaches however large N is.
Used by content/analysis/fourier-analysis-and-transforms/fourier-series.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/fourier-analysis-and-transforms/square-wave-partial-sums.py
"""
from math import pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 640, 310
X0, X1 = 60, 600            # pixel columns of t = 0 and t = T
YMID, YS = 150, 90          # pixel row of f = 0, pixels per unit of f
SUMS = [(1, BLUE, "7 4"), (5, GREEN, "2 3"), (25, RED, "")]  # N, colour, dash (not colour alone)


def S(N, t):
    """Partial sum with odd harmonics up to N; t in units of the period T."""
    return 4 / pi * sum(sin(2 * pi * n * t) / n for n in range(1, N + 1, 2))


def si_pi(steps=20000):
    """Si(pi) = integral of sin(u)/u from 0 to pi, by the midpoint rule."""
    h = pi / steps
    return sum(sin((i + 0.5) * h) / ((i + 0.5) * h) for i in range(steps)) * h


def X(t):
    return round(X0 + t * (X1 - X0))


def Y(f):
    return round(YMID - f * YS)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


gibbs = 2 / pi * si_pi()
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">',
       f'<g fill="none" stroke="{INK}">']
# axes and ticks
YB = Y(-1.45)               # bottom axis, carrying the t ticks clear of the curves
out.append(f'<path d="M{X0} {Y(1.45)}V{YB}H{X1 + 12}"/>')
out.append(f'<path d="M{X0} {YMID}H{X1}" stroke-width="0.6"/>')
ticks = "".join(f"M{X(q / 4)} {YB}v5" for q in range(5))
ticks += "".join(f"M{X0} {Y(v)}h-5" for v in (-1, 1))
out.append(f'<path d="{ticks}"/>')
# Gibbs limit
out.append(f'<path d="M{X0} {Y(gibbs)}H{X1}" stroke-dasharray="1 3"/>')
# square wave
out.append(f'<path d="M{X0} {Y(1)}H{X(0.5)}V{Y(-1)}H{X1}" stroke-width="3" stroke-opacity="0.35"/>')
# partial sums
for N, col, dash in SUMS:
    M = 180 if N < 10 else 540     # enough samples per ripple
    pts = []
    for i in range(M + 1):
        p = f"{X(i / M)},{Y(S(N, i / M))}"
        if not pts or pts[-1] != p:
            pts.append(p)
    st = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{" ".join(pts)}" stroke="{col}" stroke-width="1.6"{st}/>')
out.append("</g>")
# text
out.append('<g text-anchor="middle">')
for q, lab in [(0, "0"), (1, "T/4"), (2, "T/2"), (3, "3T/4"), (4, "T")]:
    out.append(f'<text x="{X(q / 4)}" y="{YB + 18}">{it(lab)}</text>')
out.append(f'<text x="{X1 + 22}" y="{YB + 4}">{it("t")}</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for v, lab in [(1, "1"), (-1, "−1"), (0, "0")]:
    out.append(f'<text x="{X0 - 8}" y="{Y(v) + 4}">{lab}</text>')
out.append(f'<text x="{X0 - 8}" y="{Y(gibbs) + 4}">{gibbs:.3f}</text>')
out.append("</g>")
# legend, in the empty lower-left quadrant
lx, ly = 84, 186
for k, (N, col, dash) in enumerate(SUMS):
    y = ly + 18 * k
    st = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{lx} {y}h30" stroke="{col}" stroke-width="1.6" fill="none"{st}/>')
    out.append(f'<text x="{lx + 38}" y="{y + 4}">{it("N")} = {N}</text>')
y = ly + 54
out.append(f'<path d="M{lx} {y}h30" stroke="{INK}" stroke-width="3" stroke-opacity="0.35" fill="none"/>')
out.append(f'<text x="{lx + 38}" y="{y + 4}">square wave</text>')
out.append(f'<path d="M{lx} {y + 18}h30" stroke="{INK}" stroke-dasharray="1 3" fill="none"/>')
out.append(f'<text x="{lx + 38}" y="{y + 22}">Gibbs limit (2/π) Si(π)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
