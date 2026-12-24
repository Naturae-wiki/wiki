"""Position and momentum correlations of a Gaussian EPR pair (one spatial axis).

Spread of x1 - x2: s = 1 nm. Spread of (x1 + x2)/2: L = 5 nm. Left: 2-sigma contour of the joint
density of (x1, x2); right: the same for (p1, p2) in units of hbar/nm. In each panel a result for
particle 1 leaves the narrow band of values of particle 2 marked by the bar.
Used by content/quantum-mechanics/foundations-and-interpretations/epr-paradox.md.
Run: python figures/quantum-mechanics/foundations-and-interpretations/epr-correlations.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
s, L = 1.0, 5.0
VX, CX = L**2 + s**2 / 4, L**2 - s**2 / 4                       # variance, covariance of x1, x2
VP, CP = (1 / L**2 + 4 / s**2) / 16, (1 / L**2 - 4 / s**2) / 16  # same for p1, p2, hbar = 1
R = 100  # half-width of a panel in pixels

out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" width="640" height="300" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def it(t, sub):
    return t + {"1": "₁", "2": "₂"}[sub]


def panel(x0, y0, top, v, c, given, ticks, name, unit, color, title):
    k = R / top
    X, Y = (lambda a: x0 + k * a), (lambda b: y0 - k * b)
    out.append(f'<path d="M{x0 - R} {y0}H{x0 + R}M{x0} {y0 - R}V{y0 + R}" stroke="{INK}" '
               'stroke-width="0.8" fill="none"/>')
    # Contour: principal axes along (1, 1) and (1, -1), with variances v + c and v - c.
    a, b = 2 * sqrt(v + c), 2 * sqrt(v - c)
    pts = [((a * cos(t) + b * sin(t)) / sqrt(2), (a * cos(t) - b * sin(t)) / sqrt(2))
           for t in (2 * pi * i / 90 for i in range(90))]
    out.append('<polygon points="' + " ".join(f"{X(p):.1f},{Y(q):.1f}" for p, q in pts)
               + f'" fill="{color}" fill-opacity="0.18" stroke="{color}" stroke-width="1.6"/>')
    mean, sd = c / v * given, sqrt(v - c * c / v)
    out.append(f'<path d="M{X(given):.1f} {y0 - R}V{y0 + R}" stroke="{INK}" stroke-dasharray="4 3"/>')
    out.append(f'<path d="M{X(given):.1f} {Y(mean - sd):.1f}V{Y(mean + sd):.1f}'
               f'M{X(given) - 5:.1f} {Y(mean - sd):.1f}h10M{X(given) - 5:.1f} {Y(mean + sd):.1f}h10" '
               f'stroke="{INK}" stroke-width="3"/>')
    for t in ticks:
        lab = f"{t:g}".replace("-", "−")
        out.append(f'<path d="M{X(t):.1f} {y0 - 3}v6M{x0 - 3} {Y(t):.1f}h6" stroke="{INK}"/>')
        out.append(f'<text x="{X(t):.1f}" y="{y0 + 16}" text-anchor="middle" font-size="11">{lab}</text>')
        out.append(f'<text x="{x0 - 7}" y="{Y(t) + 4:.1f}" text-anchor="end" font-size="11">{lab}</text>')
    out.append(f'<text x="{x0 + R + 4}" y="{y0 + 4}">{it(name, "1")}</text>')
    out.append(f'<text x="{x0 + 5}" y="{y0 - R - 2}">{it(name, "2")}</text>')
    out.append(f'<text x="{x0}" y="20" text-anchor="middle" font-weight="bold">{title}</text>')
    sign = f"{mean:.2f}".replace("-", "−")
    out.append(f'<text x="{x0}" y="282" text-anchor="middle">{it(name, "1")} = {given:g} {unit} '
               f'gives {it(name, "2")} = {sign} ± {sd:.2f} {unit}</text>')


panel(155, 150, 12.0, VX, CX, 5.0, (-10, 10), "x", "nm", BLUE, "Positions (nm)")
panel(480, 150, 1.2, VP, CP, 0.5, (-1, 1), "p", "ħ/nm", RED, "Momenta (ħ/nm)")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
