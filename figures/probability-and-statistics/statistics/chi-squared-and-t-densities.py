"""Densities of the chi-squared and Student t distributions.

Left: chi-squared densities x^(k/2 - 1) e^(-x/2) / (2^(k/2) Gamma(k/2)) for k = 1, 2, 5 and 10
degrees of freedom (k = 1 diverges at x = 0 and is cut at the top of the panel). The marker on
each curve sits at its mean, x = k. Right: Student t densities
Gamma((nu+1)/2) / (sqrt(nu pi) Gamma(nu/2)) (1 + t^2/nu)^(-(nu+1)/2) for nu = 1 and 4, against the
standard normal density, which they approach as nu grows.
Used by content/probability-and-statistics/statistics/chi-squared-and-student-t-distributions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/probability-and-statistics/statistics/chi-squared-and-t-densities.py
"""
from math import exp, lgamma, log, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 320
Y0, YT = 260, 40            # rows of density 0 and of the top of both panels
L0, L1, XMAX_L, DMAX_L = 55, 315, 20.0, 0.5   # left panel: columns, x range, density range
R0, R1, XMAX_R, DMAX_R = 400, 660, 5.0, 0.6  # right panel: columns, |t| range, density range


def chi2(x, k):
    if x <= 0:
        return float("inf") if k == 1 else (0.5 if k == 2 else 0.0)
    return exp((k / 2 - 1) * log(x) - x / 2 - (k / 2) * log(2) - lgamma(k / 2))


def student(t, nu):
    c = lgamma((nu + 1) / 2) - lgamma(nu / 2) - 0.5 * log(nu * pi)
    return exp(c - (nu + 1) / 2 * log(1 + t * t / nu))


def normal(t):
    return exp(-t * t / 2) / sqrt(2 * pi)


def lx(x):
    return round(L0 + x / XMAX_L * (L1 - L0))


def ly(v):
    return round(Y0 - min(v, DMAX_L) / DMAX_L * (Y0 - YT))


def rx(t):
    return round(R0 + (t + XMAX_R) / (2 * XMAX_R) * (R1 - R0))


def ry(v):
    return round(Y0 - v / DMAX_R * (Y0 - YT))


def line(pts, color, width, dash):
    uniq = []
    for p in pts:
        if not uniq or uniq[-1] != p:
            uniq.append(p)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{" ".join(uniq)}" fill="none" stroke="{color}" '
            f'stroke-width="{width}"{d}/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']
# Axes.
t_l = "".join(f"M{lx(x)} {Y0}v5" for x in range(0, 21, 5)) + "".join(
    f"M{L0} {ly(v / 10)}h-5" for v in range(6))
t_r = "".join(f"M{rx(t)} {Y0}v5" for t in range(-4, 5, 2)) + "".join(
    f"M{R0} {ry(v / 10)}h-5" for v in range(7))
out.append(f'<path d="M{L0} {YT - 6}V{Y0}H{L1}{t_l}M{R0} {YT - 6}V{Y0}H{R1}{t_r}" '
           f'stroke="{INK}" fill="none"/>')
# Left: chi-squared curves, with a marker at the mean x = k.
chis = [(1, RED, "3 3"), (2, OCHRE, "8 4"), (5, BLUE, ""), (10, GREEN, "12 3 2 3")]
for k, color, dash in chis:
    xs = [0.02 + i * 0.15 for i in range(134)]
    out.append(line([f"{lx(x)},{ly(chi2(x, k))}" for x in xs], color, 2, dash))
    out.append(f'<circle cx="{lx(k)}" cy="{ly(chi2(k, k))}" r="4" fill="{color}"/>')
# Legend inside the left panel.
for i, (k, color, dash) in enumerate(chis):
    y = 60 + 20 * i
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M190 {y}h30" stroke="{color}" stroke-width="2"{d}/>')
    out.append(f'<text x="228" y="{y + 4}" fill="{color}">k = {k}</text>')
# Right: t curves and the normal.
ts = [-XMAX_R + i * 0.1 for i in range(101)]
rights = [("ν = 1 (Cauchy)", lambda t: student(t, 1), RED, 2, "3 3"),
          ("ν = 4", lambda t: student(t, 4), BLUE, 2, ""),
          ("standard normal", normal, INK, 3.5, "1 5")]
for i, (label, fn, color, width, dash) in enumerate(rights):
    out.append(line([f"{rx(t)},{ry(fn(t))}" for t in ts], color, width, dash))
    y = 46 + 18 * i
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{R1 - 140} {y}h30" stroke="{color}" stroke-width="{width}"{d}/>')
    out.append(f'<text x="{R1 - 102}" y="{y + 4}" fill="{color}">{label}</text>')
# Tick labels and titles.
out.append('<g text-anchor="middle">')
for x in range(0, 21, 5):
    out.append(f'<text x="{lx(x)}" y="{Y0 + 19}">{x}</text>')
for t in range(-4, 5, 2):
    out.append(f'<text x="{rx(t)}" y="{Y0 + 19}">{str(t).replace("-", "−")}</text>')
out.append(f'<text x="{(L0 + L1) // 2}" y="{Y0 + 42}">value of χ² (dot: mean = k)</text>')
out.append(f'<text x="{(R0 + R1) // 2}" y="{Y0 + 42}">value of t</text>')
out.append(f'<text x="{(L0 + L1) // 2}" y="20">chi-squared, k degrees of freedom</text>')
out.append(f'<text x="{(R0 + R1) // 2}" y="20">Student t, ν degrees of freedom</text>')
out.append(f'<text transform="translate(14 {(Y0 + YT) // 2}) rotate(-90)">density</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for v in range(6):
    out.append(f'<text x="{L0 - 8}" y="{ly(v / 10) + 4}">{v / 10:.1f}</text>')
for v in range(7):
    out.append(f'<text x="{R0 - 8}" y="{ry(v / 10) + 4}">{v / 10:.1f}</text>')
out.append("</g>")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
