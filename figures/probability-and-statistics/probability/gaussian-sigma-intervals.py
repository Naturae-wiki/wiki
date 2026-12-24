"""The standard normal density and the probability within one, two and three standard deviations.

The curve is f(z) = exp(-z^2/2) / sqrt(2 pi) for the standardised variable z = (x - mu)/sigma.
Bands of decreasing shade mark |z| < 1, 1 < |z| < 2 and 2 < |z| < 3; the brackets above give the
probability of each central interval, computed here from the error function. A horizontal
dashed segment marks the full width at half maximum, 2 sqrt(2 ln 2) = 2.355 standard deviations.
Used by content/probability-and-statistics/probability/gaussian-distribution.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/probability-and-statistics/probability/gaussian-sigma-intervals.py
"""
from math import erf, exp, log, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 640, 330
X0, X1 = 50, 610            # pixel columns of z = -4 and z = +4
Y0, YTOP = 280, 120         # pixel row of f = 0 and of the peak height
F_PEAK = 1 / sqrt(2 * pi)


def f(z):
    """Standard normal density."""
    return exp(-z * z / 2) / sqrt(2 * pi)


def px(z):
    return round(X0 + (z + 4) / 8 * (X1 - X0))


def py(v):
    return round(Y0 - v / F_PEAK * (Y0 - YTOP))


def area(a, b, step=0.05):
    """Closed polygon under the curve from z = a to z = b."""
    n = round((b - a) / step)
    pts = [f"{px(a + i * (b - a) / n)},{py(f(a + i * (b - a) / n))}" for i in range(n + 1)]
    return f"{px(a)},{Y0} " + " ".join(pts) + f" {px(b)},{Y0}"


def central(k):
    """P(|Z| < k) for a standard normal Z."""
    return erf(k / sqrt(2))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
# Shaded bands: darkest in the middle, symmetric pairs outside.
shades = [(0, 1, 0.45), (1, 2, 0.25), (2, 3, 0.10)]
for a, b, op in shades:
    for lo, hi in ((a, b), (-b, -a)):
        out.append(f'<polygon points="{area(lo, hi)}" fill="{BLUE}" fill-opacity="{op}"/>')
# Curve and axis.
curve = " ".join(f"{px(i / 20 - 4)},{py(f(i / 20 - 4))}" for i in range(161))
out.append(f'<polyline points="{curve}" fill="none" stroke="{INK}" stroke-width="2"/>')
ticks = "".join(f"M{px(z)} {Y0}v5" for z in range(-4, 5))
out.append(f'<path d="M{X0} {Y0}H{X1}{ticks}" stroke="{INK}" fill="none"/>')
# FWHM: dashed segment at half the peak height.
hw = sqrt(2 * log(2))
yh = py(F_PEAK / 2)
out.append(f'<path d="M{px(-hw)} {yh}H{px(hw)}" stroke="{RED}" stroke-width="2" '
           f'stroke-dasharray="6 3"/>')
out.append(f'<circle cx="{px(-hw)}" cy="{yh}" r="3.5" fill="{RED}"/>'
           f'<circle cx="{px(hw)}" cy="{yh}" r="3.5" fill="{RED}"/>')
out.append(f'<text x="{px(hw) + 8}" y="{yh + 4}" fill="{RED}">FWHM = {2 * hw:.3f} σ</text>')
# Brackets with the probabilities, one level per interval, different dash patterns.
styles = [(1, GREEN, ""), (2, OCHRE, "8 3"), (3, INK, "2 3")]
for i, (k, color, dash) in enumerate(styles):
    y = 92 - 30 * i
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{px(-k)} {Y0 - 2}V{y}H{px(k)}V{Y0 - 2}" fill="none" stroke="{color}" '
               f'stroke-width="1.5"{d}/>')
    out.append(f'<text x="{px(0)}" y="{y - 5}" text-anchor="middle" fill="{color}">'
               f'within ±{k}σ: {100 * central(k):.2f} %</text>')
# Labels.
out.append('<g text-anchor="middle">')
for z in range(-4, 5):
    lab = "μ" if z == 0 else f'μ {"+" if z > 0 else "−"} {abs(z)}σ'
    out.append(f'<text x="{px(z)}" y="{Y0 + 19}">{lab}</text>')
out.append(f'<text x="{px(0)}" y="{Y0 + 42}">value of the Gaussian variable</text>')
out.append("</g>")
out.append('<text x="8" y="16">density f (peak 1/(σ√(2π)))</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
