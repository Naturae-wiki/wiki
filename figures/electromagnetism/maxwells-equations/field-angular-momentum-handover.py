"""Angular momentum stored in static crossed fields, and where it goes when the magnet is switched off.

Left: cross-section of a long solenoid (radius R) between two charged cylinders (radii a, b); E is
radial, B comes out of the page, so the momentum density g circulates clockwise in a < s < R.
Right: while the current falls to zero the induced field turns the two cylinders; their angular
momenta and that of the field, computed from the formulas of the page, always have the same sum.
Used by content/electromagnetism/maxwells-equations/field-conservation-laws.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/maxwells-equations/field-angular-momentum-handover.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def text(x, y, s, anchor="middle", color=INK, size=13):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}">{s}</text>')


def line(points, color=INK, width=1.8, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')


def arrow(x0, y0, x1, y1, color=INK, width=2, size=8):
    n = hypot(x1 - x0, y1 - y0)
    u, v = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - size * u, y1 - size * v
    line([(x0, y0), (bx, by)], color, width)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - size / 2 * v:.1f} {by + size / 2 * u:.1f}'
               f'L{bx + size / 2 * v:.1f} {by - size / 2 * u:.1f}z" fill="{color}"/>')


def circle(x, y, r, color=INK, width=1.8, fill="none", dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def save(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


A, R, B = 0.4, 1.0, 1.2                 # radii in units of the solenoid radius (2, 5 and 6 cm)
CX, CY, U = 160, 165, 108               # centre and pixels per unit, left panel

# --- Left: cross-section ---
circle(CX, CY, U * B, BLUE, 3)
circle(CX, CY, U * R, INK, 2, dash="6 4")
circle(CX, CY, U * A, RED, 3)
for k in range(8):                      # B out of the page: circled dots
    t = 2 * pi * k / 8 + pi / 8
    for s in (0.52, 0.88):
        x, y = CX + U * s * cos(t), CY - U * s * sin(t)
        circle(x, y, 4, INK, 1)
        circle(x, y, 1.1, INK, 1, INK)
for k in range(4):                      # E radial, outwards
    t = pi / 2 * k
    arrow(CX + U * A * cos(t), CY - U * A * sin(t), CX + U * 0.95 * cos(t), CY - U * 0.95 * sin(t), RED)
for k in range(4):                      # g: clockwise arcs
    t0, t1 = pi / 2 * k + 1.2, pi / 2 * k + 0.42
    pts = [(CX + U * 0.7 * cos(t0 + (t1 - t0) * j / 10), CY - U * 0.7 * sin(t0 + (t1 - t0) * j / 10)) for j in range(11)]
    line(pts[:-1], GREEN, 3)
    arrow(*pts[-2], *pts[-1], GREEN, 3, 10)
text(CX, CY - 4, "+Q", color=RED)
text(CX, CY + 14, "inner", color=RED)
text(CX, 318, 'outer cylinder, charge −Q', color=BLUE)
text(CX, 18, "dashed: solenoid winding")
text(CX + U * 0.66, CY - 7, "E", color=RED)
text(CX + 20, CY - U * 0.7 + 2, "g", color=GREEN, size=15)

# --- Right: angular momenta during the switch-off, in units of (mu0 n I0 Q R^2)/2 ---
X0, X1, Y0, Y1, LO, HI = 375, 575, 285, 35, -1.1, 0.3


def px(t):
    return X0 + t * (X1 - X0)


def py(v):
    return Y0 - (v - LO) / (HI - LO) * (Y0 - Y1)


line([(X0, Y1 - 8), (X0, Y0), (X1 + 5, Y0)], INK, 1)
line([(X0, py(0)), (X1, py(0))], INK, 0.8, "2 3")
for v in (-1, -0.5, 0):
    line([(X0 - 5, py(v)), (X0, py(v))], INK, 1)
    text(X0 - 9, py(v) + 5, f"{v:g}".replace("-", "−"), "end")
field = [(px(t), py(-(1 - A * A) * (1 - t))) for t in (0, 1)]
inner = [(px(t), py(A * A * t)) for t in (0, 1)]
outer = [(px(t), py(-R * R * t)) for t in (0, 1)]
total = [(px(t), py(-(1 - A * A) * (1 - t) + A * A * t - t)) for t in (0, 1)]
line(field, GREEN, 2.6)
line(inner, RED, 2.2, "8 4")
line(outer, BLUE, 2.2, "8 3 2 3")
line(total, INK, 2.2, "2 3")
text(X1 + 8, py(0) + 11, "field", "start", GREEN)
text(X1 + 8, py(A * A) + 1, "inner", "start", RED)
text(X1 + 8, py(-1) + 9, "outer", "start", BLUE)
text(X1 + 8, py(-0.84) - 1, "total", "start", INK)
text(X0, Y0 + 20, "full", "start")
text(X1, Y0 + 20, "zero")
text((X0 + X1) / 2, Y0 + 36, "current in the solenoid")
out.append(f'<text transform="translate(328 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle" font-size="13" '
           f'fill="{INK}">angular momentum (scaled)</text>')

if __name__ == "__main__":
    save(640, 332)
