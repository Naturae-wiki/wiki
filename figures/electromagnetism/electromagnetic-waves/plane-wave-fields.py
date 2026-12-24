"""A linearly polarized plane wave at one instant, from the side and from ahead.

Left: E = E0 cos(kz - wt) along x (up) and B = E/c along y, drawn obliquely (towards the viewer,
down and left), on two wavelengths of the propagation axis z. Right: the same directions seen
by someone the wave is approaching: E up, B to the left, propagation out of the page.
Used by content/electromagnetism/electromagnetic-waves/plane-waves.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electromagnetic-waves/plane-wave-fields.py
"""
from math import atan2, cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def text(x, y, s, anchor="middle", color=INK, size=14, italic=False):
    slant = ' font-style="italic"' if italic else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}"{slant}>{s}</text>')


def path(d, color=INK, width=1.5, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    extra += ' fill-opacity="0.15"' if fill != "none" else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def poly(points, close="", **kw):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + close, **kw)


def head(x, y, a, color=INK, size=9):
    """Arrowhead with its tip at (x, y), pointing at angle a (pixel axes, y downwards)."""
    bx, by = x - size * cos(a), y - size * sin(a)
    p, q = 0.42 * size * sin(a), 0.42 * size * cos(a)
    out.append(f'<path d="M{x:.1f} {y:.1f}L{bx - p:.1f} {by + q:.1f}L{bx + p:.1f} {by - q:.1f}z" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color=INK, width=2, size=9, dash=""):
    a = atan2(y1 - y0, x1 - x0)
    path(f"M{x0:.1f} {y0:.1f}L{x1 - 0.8 * size * cos(a):.1f} {y1 - 0.8 * size * sin(a):.1f}", color, width, dash)
    head(x1, y1, a, color, size)


def circle(x, y, r, color=INK, width=1.5, fill="none", dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def out_of_page(x, y, r=7, color=INK):
    circle(x, y, r, color)
    circle(x, y, 1.5, color, 1, color)


def write(w, h):
    start = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
             'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([start, *out, "</svg>"]) + "\n", encoding="utf-8")


X0, YC, LAM, AE = 50, 150, 200, 82           # start of the axis, its row, wavelength, height of E
BX, BY = -26, 42                             # oblique image of the B amplitude (unit vector y)
N = 2                                        # wavelengths drawn


def field(s):
    """Common factor of both fields at s wavelengths along the axis."""
    return cos(2 * pi * (s - 0.25))


samples = [i / 40 for i in range(int(N * 40) + 1)]
xs = [X0 + LAM * s for s in samples]
arrow(X0 - 25, YC, X0 + LAM * N + 42, YC, INK, 1.6, 10)
poly([(x + BX * field(s), YC + BY * field(s)) for x, s in zip(xs, samples)], color=BLUE, width=1.8, dash="6 3")
poly([(x, YC - AE * field(s)) for x, s in zip(xs, samples)], color=RED, width=1.8)
for i in range(1, 17):
    s, x = i / 8, X0 + LAM * i / 8
    f = field(s)
    if abs(f) > 0.1:
        arrow(x, YC, x + BX * f, YC + BY * f, BLUE, 1.3, 7)
        arrow(x, YC, x, YC - AE * f, RED, 1.6, 8)
text(X0 + LAM * 0.25 - 26, YC - AE + 10, "E", color=RED, italic=True)
text(X0 + LAM * 0.25 + BX - 12, YC + BY + 14, "B", color=BLUE, italic=True)
text(X0 + LAM * N + 38, YC + 20, "z", italic=True)
xa, xb = X0 + 0.25 * LAM, X0 + 1.25 * LAM    # from crest to crest
path(f"M{xa} 52H{xb}M{xa} 47v10M{xb} 47v10", INK, 1.2)
text((xa + xb) / 2, 44, "one wavelength λ")
text(X0 + LAM, 275, "the whole pattern moves to the right at speed c")

XR = 602
arrow(XR, YC, XR, YC - 66, RED, 2.4, 10)
arrow(XR, YC, XR - 58, YC, BLUE, 2.4, 10)
out.append(f'<circle cx="{XR}" cy="{YC}" r="9" fill="#ffffff"/>')
out_of_page(XR, YC, 9, INK)
text(XR + 14, YC - 54, "E", color=RED, italic=True)
text(XR - 50, YC - 12, "B", color=BLUE, italic=True)
text(XR - 4, YC + 32, "direction of", size=13)
text(XR - 4, YC + 49, "travel", size=13)
text(XR - 14, 44, "seen from ahead")
write(670, 290)
