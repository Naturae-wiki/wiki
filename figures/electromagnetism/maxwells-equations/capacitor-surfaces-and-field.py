"""A charging capacitor: two surfaces with the same edge, and the magnetic field in the gap.

Left: the loop C round the wire is the edge of the flat surface S1, cut by the wire, and of the
bag S2, which passes between the plates. Right: field against the distance r from the axis,
in units of mu0 I / (2 pi R): between circular plates of radius R (r/R inside, R/r outside)
and round the thin wire far from the plates (R/r everywhere).
Used by content/electromagnetism/maxwells-equations/displacement-current.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/maxwells-equations/capacitor-surfaces-and-field.py
"""
from math import atan2, cos, sin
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


def write(w, h):
    start = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
             'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([start, *out, "</svg>"]) + "\n", encoding="utf-8")


# --- Left: the capacitor from the side ---
YC, XL, XP, XM = 142, 92, 200, 262           # axis row; loop, left plate, right plate columns
path(f"M10 {YC}H{XP}M{XM} {YC}H335", INK, 2.4)
for x in (30, 312):
    head(x + 14, YC, 0, INK, 11)
text(26, YC - 14, "I", italic=True)
text(320, YC - 14, "I", italic=True)
path(f"M{XP} 90V194", RED, 6)
path(f"M{XM} 90V194", BLUE, 6)
text(XP - 9, 86, "+Q", "end", RED)
text(XM + 9, 86, "−Q", "start", BLUE)
for y in (104, 123, 161, 180):
    arrow(XP + 6, y, XM - 5, y, RED, 1.6, 8)
text(XM - 14, 214, "E grows", "start", RED, 13)
# the bag S2 starts at the loop, goes round the left plate and closes in the gap
path(f"M{XL} {YC - 44}C{XL + 20} 38 {XP + 32} 20 {XP + 32} {YC}S{XL + 20} 246 {XL} {YC + 44}", GREEN, 2, "7 4")
out.append(f'<ellipse cx="{XL}" cy="{YC}" rx="12" ry="44" fill="{GREEN}" fill-opacity="0.15" stroke="{GREEN}" stroke-width="2.4"/>')
path(f"M{XL - 12} {YC}H{XL}", INK, 2.4)
text(XL - 16, YC - 40, "C", "end", GREEN, italic=True)
text(XL - 16, YC + 34, "S1", "end", GREEN)
text(XL + 60, 212, "S2", "middle", GREEN)
text(172, 22, "One loop C, two surfaces")
text(172, 262, "S1 (shaded) is cut by the wire;")
text(172, 281, "S2 (dashed) passes through the gap")

# --- Right: the magnetic field ---
X0, Y0, SX, SY = 400, 240, 60, 95
path(f"M{X0} {Y0}V50H{X0 + SX}V{Y0}z", "none", 0, "", RED)
path(f"M{X0} 45V{Y0}H{X0 + 4 * SX + 6}" + "".join(f"M{X0 + k * SX} {Y0}v4" for k in range(5))
     + "".join(f"M{X0} {Y0 - f * SY:.0f}h-4" for f in (0, 1, 2)))
rs = [i / 20 for i in range(81)]
poly([(X0 + SX * r, Y0 - SY / r) for r in rs if r >= 0.5], color=INK, width=2, dash="6 4")
poly([(X0 + SX * r, Y0 - SY * (r if r < 1 else 1 / r)) for r in rs], color=BLUE, width=2.6)
for k in range(5):
    text(X0 + k * SX, Y0 + 19, str(k), size=13)
for f in (0, 1, 2):
    text(X0 - 8, Y0 - f * SY + 5, str(f), "end", size=13)
text(X0 + 1.05 * SX, 78, "round the thin wire", "start")
text(X0 + 1.6 * SX, Y0 - 0.8 * SY, "between the plates", "start", BLUE)
text(X0 + 26, 130, "plates", color=RED, size=13)
text(X0 + 2 * SX, Y0 + 41, "distance from the axis, r/R")
text(X0 + 2 * SX - 6, 22, "Magnetic field B / (μ₀I/2πR)")
write(660, 295)
