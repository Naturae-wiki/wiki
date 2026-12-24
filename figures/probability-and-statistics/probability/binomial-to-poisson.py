"""Binomial probabilities with the mean held at np = 2 approach the Poisson law with lambda = 2.

Grey bars: Poisson probabilities lambda^k e^(-lambda) / k! for lambda = 2. Markers on thin stems:
binomial probabilities C(n, k) p^k (1 - p)^(n - k) for n = 5, p = 0.4 (circles, dashed stems)
and n = 20, p = 0.1 (squares, solid stems). All values are computed by this script; as n grows
at fixed np the binomial points settle onto the bars.
Used by content/probability-and-statistics/probability/binomial-and-poisson-distributions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/probability-and-statistics/probability/binomial-to-poisson.py
"""
from math import comb, exp, factorial
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 620, 320
X0, Y0, YT = 70, 270, 40    # left edge of the plot, row of P = 0, row of P = P_MAX
P_MAX = 0.4
LAM, K_MAX = 2.0, 8
DX = 62                     # pixels per unit of k


def poisson(k):
    return LAM ** k * exp(-LAM) / factorial(k)


def binom(k, n):
    p = LAM / n
    return comb(n, k) * p ** k * (1 - p) ** (n - k) if k <= n else 0.0


def kx(k):
    return X0 + 30 + k * DX


def py(v):
    return round(Y0 - v / P_MAX * (Y0 - YT))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
# Gridlines and axes.
grid = "".join(f"M{X0} {py(v / 10)}H{kx(K_MAX) + 30}" for v in range(1, 5))
out.append(f'<path d="{grid}" stroke="{INK}" stroke-opacity="0.15"/>')
ticks = "".join(f"M{X0} {py(v / 10)}h-5" for v in range(5))
ticks += "".join(f"M{kx(k)} {Y0}v5" for k in range(K_MAX + 1))
out.append(f'<path d="M{X0} {YT - 10}V{Y0}H{kx(K_MAX) + 30}{ticks}" stroke="{INK}" fill="none"/>')
# Poisson bars.
for k in range(K_MAX + 1):
    y = py(poisson(k))
    out.append(f'<rect x="{kx(k) - 20}" y="{y}" width="40" height="{Y0 - y}" fill="{INK}" '
               f'fill-opacity="0.18" stroke="{INK}" stroke-opacity="0.5"/>')
# Binomial markers, offset left (n = 5) and right (n = 20) of the bar centre.
series = [(5, -9, RED, "circle", "4 3"), (20, 9, BLUE, "square", "")]
for n, off, color, kind, dash in series:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    for k in range(K_MAX + 1):
        x, y = kx(k) + off, py(binom(k, n))
        out.append(f'<path d="M{x} {Y0}V{y}" stroke="{color}" stroke-width="1.5"{d}/>')
        if kind == "circle":
            out.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>')
        else:
            out.append(f'<rect x="{x - 4}" y="{y - 4}" width="9" height="9" fill="{color}"/>')
# Labels.
out.append('<g text-anchor="middle">')
for k in range(K_MAX + 1):
    out.append(f'<text x="{kx(k)}" y="{Y0 + 19}">{k}</text>')
out.append(f'<text x="{kx(4)}" y="{Y0 + 42}">number of events k</text>')
out.append(f'<text transform="translate(18 {(Y0 + YT) // 2}) rotate(-90)">probability P(K = k)</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for v in range(5):
    out.append(f'<text x="{X0 - 8}" y="{py(v / 10) + 4}">{v / 10:.1f}</text>')
out.append("</g>")
# Legend, top right.
lx, ly = 390, 50
out.append(f'<rect x="{lx}" y="{ly - 10}" width="16" height="13" fill="{INK}" fill-opacity="0.18" '
           f'stroke="{INK}" stroke-opacity="0.5"/>')
out.append(f'<text x="{lx + 24}" y="{ly + 1}">Poisson, λ = 2</text>')
out.append(f'<circle cx="{lx + 8}" cy="{ly + 20}" r="5" fill="{RED}"/>')
out.append(f'<text x="{lx + 24}" y="{ly + 25}" fill="{RED}">binomial, n = 5, p = 0.4</text>')
out.append(f'<rect x="{lx + 4}" y="{ly + 40}" width="9" height="9" fill="{BLUE}"/>')
out.append(f'<text x="{lx + 24}" y="{ly + 49}" fill="{BLUE}">binomial, n = 20, p = 0.1</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
