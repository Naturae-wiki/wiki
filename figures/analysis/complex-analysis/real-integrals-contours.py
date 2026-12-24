"""Two contours for real integrals.

Left: the real segment [-R, R] closed by an upper semicircle, for the integral of 1/(1 + x^4).
The four poles are the fourth roots of -1; the two in the upper half plane are enclosed. The
script computes their residues, -z/4 each, and 2 pi i times their sum, pi/sqrt(2).
Right: the indented contour for e^{iz}/z, which steps over the pole at the origin on a small
clockwise semicircle; it encloses no pole and gives the integral of sin(x)/x.
Used by content/analysis/complex-analysis/real-integrals-by-contour-methods.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/complex-analysis/real-integrals-contours.py
"""
import cmath
from math import pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 640, 300
R_UNITS = 1.6                       # radius of the big arc, in units of z
S = 75                              # pixels per unit in both panels
PANELS = (165, 480)                 # pixel x of the origin in each panel
Y0 = 190                            # pixel y of the real axis

poles = [cmath.exp(1j * pi * (2 * k + 1) / 4) for k in range(4)]
upper = [z for z in poles if z.imag > 0]
res = [-z / 4 for z in upper]
integral = 2j * pi * sum(res)
assert abs(integral - pi / sqrt(2)) < 1e-12


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def xy(cx, z):
    return round(cx + z.real * S), round(Y0 - z.imag * S)


def arrow(x, y, dx, color):
    """Small arrowhead at (x, y) pointing right (dx = 1) or left (dx = -1)."""
    return (f'<path d="M{x - 6 * dx} {y - 5}L{x} {y}L{x - 6 * dx} {y + 5}" fill="none" '
            f'stroke="{color}" stroke-width="2"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
r = round(R_UNITS * S)
for cx in PANELS:
    out.append(f'<path d="M{cx - r - 25} {Y0}H{cx + r + 25}M{cx} {Y0 - r - 20}V{Y0 + 70}" '
               f'stroke="{INK}" stroke-width="0.7"/>')
    out.append(f'<text x="{cx - r}" y="{Y0 + 18}" text-anchor="middle">−{it("R")}</text>')
    out.append(f'<text x="{cx + r}" y="{Y0 + 18}" text-anchor="middle">{it("R")}</text>')

# Left panel: semicircle contour and the four poles.
cx = PANELS[0]
out.append(f'<path d="M{cx - r} {Y0}H{cx + r}A{r} {r} 0 0 0 {cx - r} {Y0}" fill="{BLUE}" '
           f'fill-opacity="0.08" stroke="{BLUE}" stroke-width="2"/>')
out.append(arrow(cx + r // 2, Y0, 1, BLUE))
out.append(arrow(cx, Y0 - r, -1, BLUE))
for z in poles:
    x, y = xy(cx, z)
    if z.imag > 0:
        out.append(f'<path d="M{x - 6} {y - 6}l12 12M{x - 6} {y + 6}l12 -12" stroke="{RED}" stroke-width="2.5"/>')
    else:
        out.append(f'<circle cx="{x}" cy="{y}" r="5" fill="none" stroke="{RED}" stroke-width="2"/>')
x, y = xy(cx, poles[0])
out.append(f'<text x="{x - 30}" y="{y + 24}" fill="{RED}">exp({it("i")}π/4)</text>')
x, y = xy(cx, poles[1])
out.append(f'<text x="{x - 50}" y="{y + 24}" fill="{RED}">exp(3{it("i")}π/4)</text>')
out.append(f'<text x="{cx - 60}" y="22" font-weight="bold">'
           f'∫ d{it("x")} / (1 + {it("x")}⁴)</text>')
out.append(f'<text x="{cx - r}" y="{Y0 + 86}">× enclosed pole,  ○ pole left outside</text>')
out.append(f'<text x="{cx - r}" y="{Y0 + 104}">2π{it("i")} × (sum of 2 residues) = '
           f'{integral.real:.4f} = π/√2</text>')

# Right panel: indented contour.
cx = PANELS[1]
eps = 16
out.append(f'<path d="M{cx - r} {Y0}H{cx - eps}A{eps} {eps} 0 0 1 {cx + eps} {Y0}H{cx + r}'
           f'A{r} {r} 0 0 0 {cx - r} {Y0}" fill="{GREEN}" fill-opacity="0.08" stroke="{GREEN}" '
           f'stroke-width="2"/>')
out.append(arrow(cx - r // 2, Y0, 1, GREEN))
out.append(arrow(cx + r // 2, Y0, 1, GREEN))
out.append(arrow(cx, Y0 - r, -1, GREEN))
out.append(f'<rect x="{cx - 4}" y="{Y0 - 4}" width="8" height="8" fill="{RED}"/>')
out.append(f'<text x="{cx + 20}" y="{Y0 - 22}" fill="{GREEN}">ε</text>')
out.append(f'<text x="{cx - 60}" y="22" font-weight="bold">'
           f'∫ exp({it("iz")}) / {it("z")}</text>')
out.append(f'<text x="{cx - r}" y="{Y0 + 86}">■ pole on the axis, stepped over</text>')
out.append(f'<text x="{cx - r}" y="{Y0 + 104}">small arc → −{it("i")}π · Res = −{it("i")}π</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(res, integral)
