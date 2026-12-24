"""Vector potential of a long solenoid, and of a pair of wires with opposite currents.

Left: field B (in units of its inside value) and vector potential A (in units of its value at the
winding, B R / 2) against the distance r from the axis: r/R inside, R/r outside.
Right: section across two long parallel wires. The curves of constant A_z, drawn at equal steps
of A_z = (mu0 I / 2 pi) ln(r_in / r_out), are the lines of B. They are circles: where
r_in / r_out = m the centre is at -(m^2 + 1)/(m^2 - 1) and the radius is 2m/(m^2 - 1),
with the wires at x = -1 (current out of the page) and x = +1 (into the page).
Used by content/electromagnetism/magnetostatics/magnetic-vector-potential.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/magnetostatics/vector-potential-solenoid-and-wires.py
"""
from math import cos, pi, sin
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


# --- Left: solenoid ---
X0, Y0, SX, SY, RM = 50, 240, 64, 170, 3.6
path(f"M{X0} {Y0}V{Y0 - SY}H{X0 + SX}V{Y0}z", "none", 0, "", BLUE)
path(f"M{X0} 45V{Y0}H{X0 + RM * SX + 10:.0f}" + "".join(f"M{X0 + k * SX} {Y0}v4" for k in range(4))
     + "".join(f"M{X0} {Y0 - f * SY:.0f}h-4" for f in (0, 0.5, 1)))
path(f"M{X0} {Y0 - SY}H{X0 + SX}V{Y0 - 1.5}H{X0 + RM * SX:.0f}", BLUE, 2.4, "7 4")
poly([(X0, Y0), (X0 + SX, Y0 - SY)] + [(X0 + SX * r, Y0 - SY / r) for r in [1 + i / 20 for i in range(53)]],
     color=RED, width=2.4)
for k in range(4):
    text(X0 + k * SX, Y0 + 19, str(k), size=13)
for f, s in ((0, "0"), (0.5, "0.5"), (1, "1")):
    text(X0 - 8, Y0 - f * SY + 5, s, "end", size=13)
text(X0 + SX / 2, 60, "B", color=BLUE, italic=True)
text(X0 + 1.55 * SX, Y0 - 0.74 * SY, "A", "start", RED, italic=True)
text(X0 + 1.55 * SX + 16, Y0 - 0.74 * SY, "∝ R/r", "start", RED)
text(X0 + 1.45 * SX, Y0 - 14, "B = 0 outside", "start", BLUE)
text(X0 + RM * SX / 2, Y0 + 44, "distance from the axis, r/R")
text(X0 + RM * SX / 2, 22, "Long solenoid of radius R")

# --- Right: two wires; the contours of A_z ---
XC, YC, S = 492, 148, 48
path(f"M{XC} 45V251", GREEN, 1.8)
head(XC, 140, -pi / 2, GREEN, 10)
for step in (1, 2, 3):
    m = 10 ** (0.304 * step)                 # equal steps of ln m; m = 2.01, 4.05, 8.17
    c, r = (m * m + 1) / (m * m - 1), 2 * m / (m * m - 1)
    for side in (-1, 1):                     # anticlockwise round the left wire, clockwise round the right
        circle(round(XC + side * c * S, 1), YC, round(r * S, 1), GREEN, 1.8)
        if step < 3:
            head(XC + side * (c - r) * S, YC - 5, -pi / 2, GREEN, 10)
            head(XC + side * (c + r) * S, YC + 5, pi / 2, GREEN, 10)
out_of_page(XC - S, YC, 6, RED)
into_page(XC + S, YC, 6, RED)
text(XC - 78, 240, "A out of page", color=INK, size=13)
text(XC + 80, 240, "A into page", color=INK, size=13)
text(XC, 270, "A = 0", color=GREEN, size=13)
text(XC, 22, "Two wires: lines of B, constant A")
write(660, 295)
