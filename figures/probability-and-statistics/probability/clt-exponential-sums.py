"""The central limit theorem at work on sums of exponential random variables.

Each X_i has density e^(-x) for x > 0 (mean 1, variance 1). The standardised sum
Z = (X_1 + ... + X_n - n) / sqrt(n) has an exact density, obtained from the gamma density of the
sum: sqrt(n) g_n(n + sqrt(n) z) with g_n(s) = s^(n-1) e^(-s) / (n-1)!. The script draws it for
n = 1, 4 and 16 together with the standard normal density, the n -> infinity limit. The skewness
of Z is 2 / sqrt(n), so the lopsidedness fades only slowly.
Used by content/probability-and-statistics/probability/central-limit-theorem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/probability-and-statistics/probability/clt-exponential-sums.py
"""
from math import exp, lgamma, log, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 620, 330
X0, X1 = 60, 590            # pixel columns of z = Z_MIN and z = Z_MAX
Y0, YT = 280, 30            # pixel rows of density 0 and density D_MAX
Z_MIN, Z_MAX, D_MAX = -3.0, 4.0, 1.0


def px(z):
    return round(X0 + (z - Z_MIN) / (Z_MAX - Z_MIN) * (X1 - X0))


def py(v):
    return round(Y0 - min(v, D_MAX) / D_MAX * (Y0 - YT))


def density(z, n):
    """Exact density of the standardised sum of n unit exponentials."""
    s = n + sqrt(n) * z
    if s <= 0:
        return 0.0
    return sqrt(n) * exp((n - 1) * log(s) - s - lgamma(n))


def normal(z):
    return exp(-z * z / 2) / sqrt(2 * pi)


def polyline(fn, color, width, dash):
    pts, z = [], Z_MIN
    while z <= Z_MAX + 1e-9:
        pt = f"{px(z)},{py(fn(z))}"
        if not pts or pts[-1] != pt:   # skip repeated pixels to keep the file small
            pts.append(pt)
        z += 0.04
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" '
            f'stroke-width="{width}"{d}/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']
ticks = "".join(f"M{px(z)} {Y0}v5" for z in range(-3, 5))
ticks += "".join(f"M{X0} {py(v / 5)}h-5" for v in range(6))
out.append(f'<path d="M{X0} {YT - 8}V{Y0}H{X1}{ticks}" stroke="{INK}" fill="none"/>')
# n = 1 jumps from 0 to 1 at z = -1: draw the jump explicitly.
curves = [(1, RED, 2, "3 3"), (4, OCHRE, 2, "8 4"), (16, BLUE, 2, "")]
for n, color, width, dash in curves:
    out.append(polyline(lambda z, n=n: density(z, n), color, width, dash))
out.append(f'<path d="M{px(-1)} {Y0}V{py(1)}" stroke="{RED}" stroke-width="2" stroke-dasharray="3 3"/>')
out.append(polyline(normal, INK, 3.5, "1 5"))
# Labels.
out.append('<g text-anchor="middle">')
for z in range(-3, 5):
    out.append(f'<text x="{px(z)}" y="{Y0 + 19}">{str(z).replace("-", "−")}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 42}">standardised sum (S − nμ)/(σ√n)</text>')
out.append(f'<text transform="translate(16 {(Y0 + YT) // 2}) rotate(-90)">probability density</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for v in range(6):
    out.append(f'<text x="{X0 - 8}" y="{py(v / 5) + 4}">{v / 5:.1f}</text>')
out.append("</g>")
# Legend with a sample of each line style.
lx, ly = 380, 50
items = [("n = 1 (skewness 2)", RED, 2, "3 3"), ("n = 4 (skewness 1)", OCHRE, 2, "8 4"),
         ("n = 16 (skewness 0.5)", BLUE, 2, ""), ("standard normal", INK, 3.5, "1 5")]
for i, (label, color, width, dash) in enumerate(items):
    y = ly + 22 * i
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{lx} {y}h34" stroke="{color}" stroke-width="{width}"{d}/>')
    out.append(f'<text x="{lx + 42}" y="{y + 4}" fill="{color}">{label}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
