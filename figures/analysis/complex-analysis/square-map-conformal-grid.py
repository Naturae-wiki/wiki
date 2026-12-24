"""The map w = z² sends a square grid to a grid of parabolas that still meet at right angles.

Left: the z-plane, with lines x = const (blue, solid) and y = const (red, dashed) over the
square 0 ≤ x, y ≤ 1.5. Right: their images under w = z², u = x² − y², v = 2xy. At the page's
example point z0 = 1 + i (image w0 = 2i) the two short arrows, one real and one imaginary step
of length 0.3, are carried to the arrows f'(z0)·h with f'(z0) = 2 + 2i: both are stretched by
|f'(z0)| = 2√2 and turned by the same angle, 45°, which is direction independence in a picture.
Used by content/analysis/complex-analysis/holomorphic-functions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/complex-analysis/square-map-conformal-grid.py
"""
import cmath
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 350
SIDE = 1.5                     # the square 0 <= x, y <= SIDE
LINES = [0.25 * k for k in range(1, 7)]
Z0, STEP = 1 + 1j, 0.3         # example point of the page and length of the test steps
LEFT = (40, 300, 160)          # pixel column of x = 0, pixel row of y = 0, pixels per unit
RIGHT = (488, 300, 56)         # the same for the w-plane (u = 0, v = 0)


def f(z):
    return z * z


def fprime(z):
    return 2 * z


def pix(z, frame):
    x0, y0, s = frame
    return round(x0 + s * z.real), round(y0 - s * z.imag)


def poly(points, frame):
    return " ".join("%d,%d" % pix(p, frame) for p in points)


def arrow(a, b, frame, color):
    """Straight arrow from complex a to complex b, head drawn with two short strokes."""
    (xa, ya), (xb, yb) = pix(a, frame), pix(b, frame)
    d = complex(xb - xa, yb - ya)
    u = d / abs(d)
    h1 = complex(xb, yb) - 9 * u * cmath.exp(0.45j)
    h2 = complex(xb, yb) - 9 * u * cmath.exp(-0.45j)
    return (f'<path d="M{xa} {ya}L{xb} {yb}M{round(h1.real)} {round(h1.imag)}L{xb} {yb}'
            f'L{round(h2.real)} {round(h2.imag)}" stroke="{color}" stroke-width="2.5" fill="none"/>')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


N = 24
ts = [SIDE * k / N for k in range(N + 1)]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round" stroke-linecap="round">', '<g fill="none">']

# Axes of both planes.
for frame, (lo, hi), (vlo, vhi) in ((LEFT, (0, 1.75), (0, 1.7)), (RIGHT, (-2.6, 2.6), (0, 4.75))):
    xa, ya = pix(complex(lo, 0), frame)
    xb, _ = pix(complex(hi, 0), frame)
    xo, yt = pix(complex(0, vhi), frame)
    out.append(f'<path d="M{xa} {ya}H{xb}M{xo} {ya}V{yt}" stroke="{INK}"/>')

# Grid lines and their images; the lines through z0 are drawn thicker.
for c in LINES:
    wide = ' stroke-width="2.2"' if c == 1.0 else ' stroke-width="1.2"'
    vert = [complex(c, t) for t in ts]       # x = c
    hor = [complex(t, c) for t in ts]        # y = c
    out.append(f'<polyline points="{poly(vert, LEFT)}" stroke="{BLUE}"{wide}/>')
    out.append(f'<polyline points="{poly(hor, LEFT)}" stroke="{RED}" stroke-dasharray="6 4"{wide}/>')
    out.append(f'<polyline points="{poly([f(z) for z in vert], RIGHT)}" stroke="{BLUE}"{wide}/>')
    out.append(f'<polyline points="{poly([f(z) for z in hor], RIGHT)}" stroke="{RED}" '
               f'stroke-dasharray="6 4"{wide}/>')
out.append("</g>")

# Test steps at z0 and their images f'(z0) h at w0.
w0, d = f(Z0), fprime(Z0)
for h, color in ((STEP, OCHRE), (STEP * 1j, GREEN)):
    out.append(arrow(Z0, Z0 + h, LEFT, color))
    out.append(arrow(w0, w0 + d * h, RIGHT, color))
for z, frame in ((Z0, LEFT), (w0, RIGHT)):
    x, y = pix(z, frame)
    out.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{INK}"/>')

# Map arrow between the panels.
out.append(f'<path d="M318 160H372M364 154L372 160L364 166" stroke="{INK}" stroke-width="1.5" fill="none"/>')
out.append(f'<text x="322" y="148">{it("w")} = {it("z")}²</text>')

# Labels.
xz, yz = pix(Z0, LEFT)
xw, yw = pix(w0, RIGHT)
ang = cmath.phase(d) * 180 / cmath.pi
out += [
    f'<text x="{pix(1.75, LEFT)[0] + 6}" y="{LEFT[1] + 4}">{it("x")}</text>',
    f'<text x="{LEFT[0] - 4}" y="{pix(1.7j, LEFT)[1] - 6}">{it("y")}</text>',
    f'<text x="{pix(2.6, RIGHT)[0] + 6}" y="{RIGHT[1] + 4}">{it("u")}</text>',
    f'<text x="{RIGHT[0] - 4}" y="{pix(4.75j, RIGHT)[1] - 6}">{it("v")}</text>',
    f'<text x="{LEFT[0]}" y="{H - 22}">{it("z")}-plane: {it("x")} = const (solid),</text>',
    f'<text x="{LEFT[0]}" y="{H - 7}">{it("y")} = const (dashed)</text>',
    f'<text x="{xz + 8}" y="{yz + 16}">{it("z")}₀ = 1 + {it("i")}</text>',
    f'<text x="{xw + 12}" y="{yw + 5}">{it("w")}₀ = {w0.imag:g}{it("i")}</text>',
    f'<text x="{RIGHT[0] - 210}" y="{H - 22}">{it("w")}-plane: images, parabolas meeting at 90°</text>',
    f'<text x="{RIGHT[0] - 210}" y="{H - 7}">{it("f")}′({it("z")}₀) = {d.real:g} + {d.imag:g}{it("i")}: '
    f'steps stretched ×{abs(d):.2f}, turned {ang:.0f}°</text>',
]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
