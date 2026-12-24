"""A spring of constant 400 N/m. Left: the pushing force against the compression; the work of each
successive centimetre is a strip, in the ratio 1:3:5:7:9. Right: the stored energy, a parabola.
Used by content/mechanics/work-and-energy/elastic-potential-energy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/work-and-energy/elastic-energy-strips.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
K = 400.0                   # spring constant, N/m
Y0, Y1 = 245, 35            # pixel rows of the bottom and the top of both plots

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, extra="", fill="none"):
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(points):
    """SVG path data through a list of pixel points."""
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)


def dot(x, y, color=INK, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')



def energy(cm):
    """Stored energy in joules for a deformation in centimetres."""
    return 0.5 * K * (cm / 100) ** 2


# --- Left: force against compression ---
X0, SX, SF = 58, 44, (Y0 - Y1) / 22


def fy(f):
    return Y0 - SF * f


for i in range(5):
    a, b = X0 + SX * i, X0 + SX * (i + 1)
    out.append(f'<path d="M{a} {Y0}V{fy(4 * i):.1f}L{b} {fy(4 * i + 4):.1f}V{Y0}Z" fill="{BLUE}" '
               f'fill-opacity="{0.12 + 0.09 * i:.2f}" stroke="{BLUE}" stroke-width="0.8"/>')
    e = energy(i + 1) - energy(i)
    if i == 0:
        text(a + 5, fy(6.3), f"{e:.2f} J", BLUE, "start")
    else:
        text((a + b) / 2, fy(2 * i + 0.5), f"{e:.2f} J", INK)
path(f"M{X0} {fy(0):.1f}L{X0 + 5.3 * SX:.1f} {fy(21.2):.1f}", RED, 2.2)
path(f"M{X0} {Y1}V{Y0}H{X0 + 5.5 * SX:.1f}")
path("".join(f"M{X0 + SX * i} {Y0}v4" for i in range(6)) + "".join(f"M{X0} {fy(f):.1f}h-4" for f in range(0, 21, 5)))
for i in range(6):
    text(X0 + SX * i, Y0 + 17, str(i))
for f in range(0, 21, 5):
    text(X0 - 8, fy(f) + 4, str(f), INK, "end")
text(X0 + 2.75 * SX, Y0 + 37, "compression (cm)")
text(0, 0, "force needed (N)", INK, "middle", f' transform="translate(20 {(Y0 + Y1) / 2}) rotate(-90)"')
text(X0 + 20, 50, "sum of the strips: 0.50 J", INK, "start")

# --- Right: energy against deformation ---
XC, SD, SE = 510, 24, (Y0 - Y1) / 0.6


def ey(e):
    return Y0 - SE * e


XL = XC - 5.6 * SD
path(f"M{XL:.1f} {Y1}V{Y0}H{XC + 5.6 * SD:.1f}")
path("".join(f"M{XC + SD * i:.1f} {Y0}v4" for i in range(-5, 6)) +
     "".join(f"M{XL:.1f} {ey(e / 10):.1f}h-4" for e in range(6)))
path(f"M{XC} {Y0}V{Y1}", INK, 0.8, ' stroke-dasharray="2 3"')
path(curve([(XC + SD * c / 4, ey(energy(c / 4))) for c in range(-21, 22)]), RED, 2.2)
for c in (-5, -2.5, 2.5, 5):
    path(f"M{XC} {ey(energy(c)):.1f}H{XC + SD * c:.1f}", BLUE, 1, ' stroke-dasharray="5 3"')
    dot(XC + SD * c, ey(energy(c)), BLUE)
text(XC + 5, ey(0.5) - 7, "0.50 J", BLUE, "start")
text(XC + 5, ey(0.125) - 7, "0.125 J", BLUE, "start")
for i in (-5, 0, 5):
    text(XC + SD * i, Y0 + 17, str(i).replace("-", "−"))
for e in range(6):
    text(XL - 8, ey(e / 10) + 4, f"{e / 10:.1f}", INK, "end")
text(XC - 3.8 * SD, Y0 + 37, "compressed")
text(XC + 3.8 * SD, Y0 + 37, "stretched")
text(XC, Y0 + 37, f"{it('x')} (cm)")
text(0, 0, "stored energy (J)", INK, "middle", f' transform="translate(336 {(Y0 + Y1) / 2}) rotate(-90)"')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
