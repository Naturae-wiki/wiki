"""Why a lopsided potential doubles the frequency.

Left: the potential energy of a bound electron, x^2/2 for a perfect spring and x^2/2 + a x^3/3 with
a = 0.25 for a medium without inversion symmetry (arbitrary units). Right: the polarization
P = E + b E^2 with b = 0.35 produced by a field E = cos(omega t), and its three components: at the
frequency of the field, at twice that frequency and constant.
Used by content/optics/nonlinear-optics/second-order-susceptibility.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/nonlinear-optics/anharmonic-potential-and-harmonics.py
"""
from math import cos, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 320
A3, B2 = 0.25, 0.35                     # cubic term of the potential, quadratic response
CX, BASE, SX, SY = 140, 262, 52, 88     # left plot


def poly(pts, style):
    return ('<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
            + f'" fill="none" {style}/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: potentials ---
out.append(f'<path d="M{CX - 118} {BASE}H{CX + 122}m-7 -4l7 4l-7 4M{CX} {BASE}V40" fill="none" stroke="{INK}"/>')
for a, style in ((0, f'stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"'),
                 (A3, f'stroke="{RED}" stroke-width="2.4"')):
    pts = [(x, x * x / 2 + a * x ** 3 / 3) for x in (i / 20 - 2.2 for i in range(89))]
    out.append(poly([(CX + SX * x, BASE - SY * u) for x, u in pts if u < 2.2], style))
# Extreme positions of the lopsided spring at one energy
level = 0.8


def turning(lo, hi):
    """Root of U(x) = level between lo and hi, by bisection."""
    f = lambda x: x * x / 2 + A3 * x ** 3 / 3 - level
    up = f(hi) > 0
    for _ in range(50):
        mid = (lo + hi) / 2
        if (f(mid) > 0) == up:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


xl, xr = turning(0, -2), turning(0, 2)
y = BASE - SY * level
out.append(f'<path d="M{CX + SX * xl:.1f} {y:.1f}H{CX + SX * xr:.1f}" stroke="{INK}" stroke-width="1.5"/>')
mid = CX + SX * (xl + xr) / 2
out.append(f'<circle cx="{mid:.1f}" cy="{y:.1f}" r="4.5" fill="{INK}"/>')
out.append(f'<text x="{CX}" y="28" text-anchor="middle">potential energy</text>'
           f'<text x="{CX}" y="{BASE + 22}" text-anchor="middle">displacement</text>'
           f'<text x="8" y="{H - 14}" fill="{BLUE}">dashed: symmetric</text>'
           f'<text x="152" y="{H - 14}" fill="{RED}">solid: lopsided</text>')

# --- Right: polarization and its components ---
X0, X1 = 305, 500
ROWS = [(68, "total polarization", RED, lambda p: cos(p) + B2 * cos(p) ** 2, 2.4, ""),
        (150, "same frequency", INK, cos, 1.6, "7 4"),
        (222, "double frequency", GREEN, lambda p: B2 / 2 * cos(2 * p), 2, ""),
        (276, "constant", BLUE, lambda p: B2 / 2, 2, "2 3")]
for y0, name, color, f, width, dash in ROWS:
    out.append(f'<path d="M{X0} {y0}H{X1}" stroke="{INK}" stroke-width="0.6"/>')
    d = f' stroke-dasharray="{dash}"' if dash else ""
    pts = [(X0 + (X1 - X0) * i / 80, y0 - 34 * f(4 * pi * i / 80)) for i in range(81)]
    out.append(poly(pts, f'stroke="{color}" stroke-width="{width}"{d}'))
    out.append(f'<text x="{X1 + 14}" y="{y0 + 4}" fill="{color}">{name}</text>')
for y0, s in ((112, "="), (190, "+"), (252, "+")):
    out.append(f'<text x="{X1 + 70}" y="{y0}" font-size="16" text-anchor="middle">{s}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{H - 14}" text-anchor="middle">time</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
