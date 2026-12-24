"""Where the energy of a circuit flows: into a resistive wire, and along a coaxial cable.

Left: a wire with current to the right. E is along the wire and B circles it, so S = E x B / mu0
points into the wire from all sides. Right: fraction of the power VI of a coaxial cable carried
between the inner conductor (radius a) and radius r, ln(r/a) / ln(b/a), for b = 5a, and the
flux density S relative to its value at r = a, (a/r)^2.
Used by content/electromagnetism/maxwells-equations/poynting-theorem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/maxwells-equations/energy-flow-wire-and-coax.py
"""
from math import atan2, cos, log, sin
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


def into_page(x, y, r=7, color=INK):
    c = r * 0.7
    circle(x, y, r, color)
    path(f"M{x - c:.1f} {y - c:.1f}L{x + c:.1f} {y + c:.1f}M{x - c:.1f} {y + c:.1f}L{x + c:.1f} {y - c:.1f}", color)


def write(w, h):
    start = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
             'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([start, *out, "</svg>"]) + "\n", encoding="utf-8")


# --- Left: a piece of wire seen from the side ---
XA, XB, YT, YB = 40, 300, 122, 182            # the wire
path(f"M{XA} {YT}H{XB}V{YB}H{XA}z", "none", 0, "", INK)
path(f"M{XA} {YT}H{XB}M{XA} {YB}H{XB}", INK, 2)
arrow(64, 152, 134, 152, INK, 3, 11)
text(146, 157, "I", italic=True)
arrow(178, 152, 256, 152, RED, 2.2, 10, "")
text(270, 157, "E", color=RED, italic=True)
for x in (80, 135, 190, 245):
    arrow(x, YT - 46, x, YT - 5, GREEN, 2.4, 10)
    arrow(x, YB + 46, x, YB + 5, GREEN, 2.4, 10)
for x in (107, 217):                          # B comes out of the page above, goes in below
    out_of_page(x, YT - 24, 8, BLUE)
    into_page(x, YB + 24, 8, BLUE)
text(162, YT - 19, "B", color=BLUE, italic=True)
text(162, YB + 29, "B", color=BLUE, italic=True)
text(270, YT - 19, "S", color=GREEN, italic=True)
text(270, YB + 29, "S", color=GREEN, italic=True)
text(170, 22, "Resistive wire: energy enters")
text(170, 42, "through the side")
text(170, 262, "the heat RI² comes in from the field")

# --- Right: coaxial cable ---
X0, Y0, SX, SY, B = 404, 238, 56, 160, 5
path(f"M{X0} {Y0}V58" + f"M{X0} {Y0}H{X0 + 4 * SX + 8}" + "".join(f"M{X0 + k * SX} {Y0}v4" for k in range(5))
     + "".join(f"M{X0} {Y0 - f * SY:.0f}h-4" for f in (0, 0.5, 1)))
path(f"M{X0} {Y0 - SY}H{X0 + 4 * SX}", INK, 1, "2 4")
rs = [1 + i / 20 for i in range(81)]
poly([(X0 + SX * (r - 1), Y0 - SY * log(r) / log(B)) for r in rs], color=GREEN, width=2.6)
poly([(X0 + SX * (r - 1), Y0 - SY / r**2) for r in rs], color=RED, width=2, dash="7 4")
for k in range(5):
    text(X0 + k * SX, Y0 + 19, str(k + 1), size=13)
for f, s in ((0, "0"), (0.5, "0.5"), (1, "1")):
    text(X0 - 8, Y0 - f * SY + 5, s, "end", size=13)
text(X0 + 1.9 * SX, Y0 - 0.86 * SY, "power within r", "end", GREEN, 13)
text(X0 + 1.9 * SX, Y0 - 0.2 * SY, "energy flux S", "start", RED, 13)
text(X0 + 2 * SX, Y0 + 42, "distance from the axis, r/a")
text(X0 + 2 * SX - 8, 22, "Coaxial cable, b = 5a:")
text(X0 + 2 * SX - 8, 42, "energy between the conductors")
write(660, 290)
