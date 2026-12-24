"""Two sources of the same angular extent and the coherence they produce.

Left: a uniform disc 5 milliarcseconds across, and two equal points 5 milliarcseconds apart. Right:
modulus of the complex degree of coherence at a wavelength of 2.2 micrometres against the separation of
the two points where the light is collected (baseline along the line of the pair): |2 J1(v)/v| for the
disc and |cos v| for the pair, with v = pi * angle * baseline / wavelength.
Used by content/optics/coherence/van-cittert-zernike-theorem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/coherence/source-shape-and-coherence.py
"""
from math import cos, pi, radians, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 310
ANGLE, LAM = radians(5e-3 / 3600), 2.2e-6         # rad, m


def j1(x, n=200):
    """Bessel function J1 from its integral representation (midpoint rule)."""
    return sum(cos(t - x * sin(t)) for t in (pi * (i + 0.5) / n for i in range(n))) / n


def disc(b):
    v = pi * ANGLE * b / LAM
    return abs(2 * j1(v) / v) if v else 1


def pair(b):
    return abs(cos(pi * ANGLE * b / LAM))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: the sources, same scale ---
CX, R = 100, 38
out.append(f'<text x="{CX}" y="24" text-anchor="middle">source in the sky</text>'
           f'<circle cx="{CX}" cy="88" r="{R}" fill="{BLUE}" fill-opacity="0.35" stroke="{BLUE}" stroke-width="2"/>'
           f'<text x="{CX}" y="93" text-anchor="middle">disc</text>')
for s in (-1, 1):
    out.append(f'<circle cx="{CX + s * R}" cy="196" r="5" fill="{RED}"/>')
out.append(f'<text x="{CX}" y="201" text-anchor="middle">pair</text>')
out.append(f'<path d="M{CX - R} 206V244M{CX + R} 206V244" stroke="{INK}" stroke-dasharray="2 3"/>'
           f'<path d="M{CX - R} 238H{CX + R}m-6 -4l6 4l-6 4M{CX - R + 6} 234l-6 4l6 4" fill="none" stroke="{INK}"/>'
           f'<text x="{CX}" y="262" text-anchor="middle">5 milliarcseconds</text>')

# --- Right: degree of coherence ---
X0, X1, Y0, Y1, BMAX = 250, 630, 250, 50, 200


def bx(b):
    return X0 + (X1 - X0) * b / BMAX


def gy(g):
    return Y0 - (Y0 - Y1) * g


out.append(f'<path d="M{X0} {Y1 - 10}V{Y0}H{X1 + 8}' + "".join(f"M{bx(b):.0f} {Y0}v5" for b in range(0, 201, 50))
           + "".join(f"M{X0} {gy(g):.0f}h-5" for g in (0, 0.5, 1)) + f'" fill="none" stroke="{INK}"/>')
for f, style in ((disc, f'stroke="{BLUE}" stroke-width="2.4"'),
                 (pair, f'stroke="{RED}" stroke-width="2" stroke-dasharray="7 4"')):
    # The step is chosen so that the zeros of the pair are sampled closely.
    pts = " ".join(f"{bx(b):.1f},{gy(f(b)):.1f}" for b in (BMAX * i / 176 for i in range(177)))
    out.append(f'<polyline points="{pts}" fill="none" {style}/>')
for b in range(0, 201, 50):
    out.append(f'<text x="{bx(b):.0f}" y="{Y0 + 20}" text-anchor="middle">{b}</text>')
for g in (0, 0.5, 1):
    out.append(f'<text x="{X0 - 9}" y="{gy(g) + 5:.0f}" text-anchor="end">{g:g}</text>')
out.append(f'<text x="{X0 - 30}" y="24">degree of coherence (modulus)</text>'
           f'<text x="{bx(30):.0f}" y="{gy(0.93):.0f}" fill="{BLUE}">disc</text>'
           f'<text x="{bx(108):.0f}" y="{gy(0.9):.0f}" fill="{RED}">pair</text>'
           f'<text x="{(X0 + X1) // 2}" y="{H - 14}" text-anchor="middle">baseline (m)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
