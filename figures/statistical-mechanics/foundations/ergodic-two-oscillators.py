"""Ergodic or not: two independent oscillators with energy E = 0.1 J, of which 0.064 J in the first.

Left: orbits in the plane of the scaled coordinates X, Y (X^2 + Y^2 <= 1 is the region allowed by
the total energy, in units where 2E = 1): a closed ellipse for equal frequencies, a curve that
fills a rectangle, never the disc, for frequency ratio sqrt(2). Right: running time average of X*Y
for both, with the microcanonical average 0.
Used by content/statistical-mechanics/foundations/ergodic-hypothesis.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/foundations/ergodic-two-oscillators.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 320
AX, AY, PHASE = 0.8, 0.6, pi / 3      # amplitudes (AX^2 + AY^2 = 1) and phase of X
W1, W2 = 2.0, 2.0 * sqrt(2)           # angular frequencies, rad/s
CX, CY, R = 155, 160, 118             # left plot: centre and radius of the disc
X0, X1, Y0, Y1 = 390, 660, 262, 40    # right plot
T_MAX, A_MIN, A_MAX = 60.0, -0.12, 0.24


def average(w2, t):
    """Time average over [0, t] of AX cos(W1 s + PHASE) * AY cos(w2 s)."""
    total = 0.0
    for w in (W1 + w2, W1 - w2):
        total += cos(PHASE) if w == 0 else (sin(w * t + PHASE) - sin(PHASE)) / (w * t)
    return AX * AY * total / 2


def tx(t):
    return X0 + t / T_MAX * (X1 - X0)


def ay(a):
    return Y0 - (a - A_MIN) / (A_MAX - A_MIN) * (Y0 - Y1)


def orbit(w2, t_end, n):
    pts = []
    for i in range(n + 1):
        t = t_end * i / n
        pts.append(f"{CX + R * AX * cos(W1 * t + PHASE):.1f},{CY - R * AY * cos(w2 * t):.1f}")
    return " ".join(pts)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">']
out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" stroke-dasharray="2 4" stroke-width="1.5"/>')
out.append(f'<polyline points="{orbit(W2, 44, 620)}" stroke="{BLUE}" stroke-width="0.8"/>')
out.append(f'<polyline points="{orbit(W1, pi, 60)}" stroke="{RED}" stroke-width="3" '
           f'stroke-dasharray="8 4"/>')
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}"/>')
out.append('<path d="' + "".join(f"M{tx(t):.1f} {Y0}v4" for t in range(0, 61, 20))
           + "".join(f"M{X0} {ay(a):.1f}h-4" for a in (-0.1, 0, 0.1, 0.2)) + '"/>')
out.append(f'<path d="M{X0} {ay(0):.1f}H{X1}" stroke-dasharray="2 4" stroke-width="1.5"/>')
for w2, color, style in ((W2, BLUE, 'stroke-width="1.5"'),
                         (W1, RED, 'stroke-width="2.5" stroke-dasharray="8 4"')):
    pts = " ".join(f"{tx(t):.1f},{ay(average(w2, t)):.1f}" for t in (0.3 * i for i in range(1, 201)))
    out.append(f'<polyline points="{pts}" stroke="{color}" {style}/>')
out.append("</g>")

out.append('<g text-anchor="middle">')
out.append(f'<text x="{CX}" y="20">scaled plane (X, Y)</text>')
out.append(f'<text x="{CX}" y="36" font-size="11">dotted circle: limit set by the energy</text>')
out.append(f'<text x="{CX}" y="300" fill="{RED}">dashed: equal frequencies</text>')
out.append(f'<text x="{CX}" y="315" fill="{BLUE}">solid: frequency ratio √2</text>')
for t in range(0, 61, 20):
    out.append(f'<text x="{tx(t):.1f}" y="{Y0 + 18}">{t}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 38}">averaging time τ (s)</text>')
out.append(f'<text transform="translate(340 {(Y0 + Y1) / 2}) rotate(-90)">'
           f'time average of XY</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for a in (-0.1, 0, 0.1, 0.2):
    out.append(f'<text x="{X0 - 8}" y="{ay(a) + 4:.1f}">{f"{a:g}".replace("-", "−")}</text>')
out.append(f'<text x="{X1}" y="{ay(0.12) - 12:.1f}" fill="{RED}">equal frequencies: → 0.12</text>')
out.append(f'<text x="{X1}" y="{ay(0) - 14:.1f}" fill="{BLUE}">ratio √2: → 0</text>')
out.append(f'<text x="{X1}" y="{ay(0) + 26:.1f}">dotted: microcanonical average, 0</text>')
out.append("</g>")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
