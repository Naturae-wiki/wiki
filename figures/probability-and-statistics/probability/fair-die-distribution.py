"""Distribution of a fair die: probabilities, mean, standard deviation and the CDF.

Left: the probabilities p_i = 1/6 of the six faces, with the mean mu = 3.5 and the interval
from mu - sigma to mu + sigma (sigma = sqrt(35/12), about 1.708). Right: the cumulative
distribution function F(x) = P(X <= x), a staircase that jumps by 1/6 at each face; the filled
dot is the value of F at the jump. All numbers are computed below from the six faces.
Used by content/probability-and-statistics/probability/random-variables.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/probability-and-statistics/probability/fair-die-distribution.py
"""
from fractions import Fraction
from math import sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 300
Y0, Y1 = 250, 40                 # pixel rows of the bottom and the top of both plots
FACES = range(1, 7)
P = Fraction(1, len(FACES))      # probability of each face

mean = sum(x * P for x in FACES)                          # 7/2
variance = sum(x * x * P for x in FACES) - mean ** 2      # 35/12
sigma = sqrt(variance)


def xl(x):
    """Left plot: value -> pixel column."""
    return round(60 + 36 * x)


def yl(p):
    """Left plot: probability (up to 0.25) -> pixel row."""
    return round(Y0 - float(p) / 0.25 * (Y0 - Y1))


def xr(x):
    """Right plot: value -> pixel column."""
    return round(390 + 36 * x)


def yr(f):
    """Right plot: cumulative probability -> pixel row."""
    return round(Y0 - float(f) * (Y0 - Y1))


def cdf(x):
    return sum(P for k in FACES if k <= x)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']

# --- Left: probabilities of the faces ---
for k in FACES:
    out.append(f'<rect x="{xl(k) - 11}" y="{yl(P)}" width="22" height="{Y0 - yl(P)}" '
               f'fill="{BLUE}" fill-opacity="0.75"/>')
ticks = "".join(f"M{xl(k)} {Y0}v4" for k in FACES) + f"M{xl(0)} {yl(P)}h-4M{xl(0)} {yl(0)}h-4"
out.append(f'<path d="M{xl(0)} {Y1}V{Y0}H{xl(7)}{ticks}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{xl(mean)} {Y0}V{yl(0.235)}" fill="none" stroke="{RED}" stroke-width="2" '
           f'stroke-dasharray="6 3"/>')
ys, a, b = yl(0.19), xl(mean - sigma), xl(mean + sigma)
out.append(f'<path d="M{a} {ys}H{b}M{a + 7} {ys - 4}L{a} {ys}l7 4M{b - 7} {ys - 4}L{b} {ys}l-7 4" '
           f'fill="none" stroke="{RED}" stroke-width="2"/>')
out.append(f'<text x="{xl(mean)}" y="{yl(0.235) - 6}" text-anchor="middle" fill="{RED}">'
           f'mean μ = {float(mean):g}</text>')
out.append(f'<text x="{xl(mean) - 8}" y="{ys - 7}" text-anchor="end" fill="{RED}">μ ± σ</text>')
out.append(f'<text x="{xl(mean) + 8}" y="{ys - 7}" fill="{RED}">σ ≈ {sigma:.3f}</text>')

# --- Right: cumulative distribution function ---
ticks = "".join(f"M{xr(k)} {Y0}v4" for k in FACES)
ticks += "".join(f"M{xr(0)} {yr(k * P)}h-4" for k in range(7))
out.append(f'<path d="M{xr(0)} {Y1}V{Y0}H{xr(7)}{ticks}" fill="none" stroke="{INK}"/>')
steps = "".join(f"M{xr(k)} {yr(cdf(k))}H{xr(min(k + 1, 7))}" for k in range(7))
jumps = "".join(f"M{xr(k)} {yr(cdf(k - 1))}V{yr(cdf(k))}" for k in FACES)
out.append(f'<path d="{steps}" fill="none" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<path d="{jumps}" fill="none" stroke="{BLUE}" stroke-dasharray="2 3"/>')
for k in FACES:
    out.append(f'<circle cx="{xr(k)}" cy="{yr(cdf(k - 1))}" r="4" fill="#fff" stroke="{BLUE}" '
               f'stroke-width="2"/>')
    out.append(f'<circle cx="{xr(k)}" cy="{yr(cdf(k))}" r="4" fill="{BLUE}"/>')

# --- Text ---
out.append('<g text-anchor="middle">')
for k in FACES:
    out.append(f'<text x="{xl(k)}" y="{Y0 + 17}">{k}</text>')
    out.append(f'<text x="{xr(k)}" y="{Y0 + 17}">{k}</text>')
out.append(f'<text x="{xl(3.5)}" y="{Y0 + 38}">face shown by the die</text>')
out.append(f'<text x="{xr(3.5)}" y="{Y0 + 38}">x</text>')
out.append(f'<text x="{xl(3.5)}" y="16" font-weight="bold">probabilities P(X = x)</text>')
out.append(f'<text x="{xr(3.5)}" y="16" font-weight="bold">cumulative distribution F(x) = P(X ≤ x)'
           f'</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
out.append(f'<text x="{xl(0) - 7}" y="{yl(0) + 4}">0</text>')
out.append(f'<text x="{xl(0) - 7}" y="{yl(P) + 4}">{P}</text>')
for k in range(7):
    out.append(f'<text x="{xr(0) - 7}" y="{yr(k * P) + 4}">{k * P}</text>')
out.append("</g>")
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
