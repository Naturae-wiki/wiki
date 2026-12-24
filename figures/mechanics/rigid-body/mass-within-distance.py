"""Slicing a solid sphere into discs, and why the coefficients of I = c M R^2 differ.

Right: fraction F of the mass within distance r of the axis, against u = (r/R)^2. Since
c = integral of u dF = 1 - integral of F du, the area above each curve is the coefficient c.
Used by content/mechanics/rigid-body/moments-of-inertia-of-common-bodies.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/rigid-body/mass-within-distance.py
"""
from math import hypot, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def it(s, sub=""):
    """Italic symbol with an optional subscript."""
    tail = f'<tspan font-size="9" dy="3">{sub}</tspan><tspan dy="-3">\u200b</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{tail}'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, w=1.5, dash="", fill="none", extra=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="{w}" fill="{fill}"{da}{extra}/>')


def poly(pts):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def arrow(x0, y0, x1, y1, color=INK, w=2, dash=""):
    """Straight arrow from (x0, y0) to (x1, y1), in pixels."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, w, dash)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 4 * uy:.1f} {by + 4 * ux:.1f}'
               f'L{bx + 4 * uy:.1f} {by - 4 * ux:.1f}z" fill="{color}"/>')


# --- Left: a sphere cut into discs perpendicular to the axis ---
CX, CY, R = 140, 158, 105
z = 0.5 * R
s = sqrt(R * R - z * z)
path(f"M{CX - R} {CY}a{R} {R} 0 1 0 {2 * R} 0a{R} {R} 0 1 0 {-2 * R} 0", INK, 2)
path(f"M{CX} 18V290", INK, 1.2, "8 3 2 3")
path(f"M{CX - s:.1f} {CY - z - 5:.1f}h{2 * s:.1f}v10h{-2 * s:.1f}z", BLUE, 1.5, "", BLUE, ' fill-opacity="0.25"')
path(f"M{CX - R} {CY}h{2 * R}", INK, 1, "2 4")
arrow(CX, CY, CX + s, CY - z, RED)
text(CX + 52, CY - 14, it("R"), "start", RED)
arrow(CX, CY, CX, CY - z + 6, OCHRE)
text(CX - 8, CY - 20, it("z"), "end", OCHRE)
text(CX - 10, CY - z - 12, f"√({it('R')}² − {it('z')}²)", "end", BLUE)
text(CX - s - 8, CY - z + 1, f"d{it('z')}", "end", BLUE)
text(CX + 6, 26, "axis")
text(CX, 306, "one disc of a solid sphere", "middle")

# --- Right: F against u ---
X0, X1, Y0, Y1 = 350, 610, 262, 30


def px(u):
    return X0 + u * (X1 - X0)


def py(f):
    return Y0 - f * (Y0 - Y1)


path(f"M{X0} {Y1}V{Y0}H{X1}")
path("".join(f"M{px(k / 4):.1f} {Y0}v4M{X0} {py(k / 4):.1f}h-4" for k in range(5)), INK, 1)
for k in range(5):
    text(px(k / 4), Y0 + 17, f"{k / 4:g}", "middle")
    text(X0 - 7, py(k / 4) + 4, f"{k / 4:g}", "end")
grid = [1 - (1 - i / 40) ** 2 for i in range(41)]  # denser near u = 1, where the curves are steep
curves = [(lambda u: 1 - (1 - u) ** 1.5, GREEN, ""), (lambda u: u, BLUE, "8 4"),
          (lambda u: 1 - sqrt(1 - u), OCHRE, "2 3")]
sphere = poly((px(u), py(curves[0][0](u))) for u in grid)
path(sphere + f"L{px(1):.1f} {py(1):.1f}L{px(0):.1f} {py(1):.1f}z", "none", 0, "", GREEN, ' fill-opacity="0.15"')
for f, color, dash in curves:
    path(poly((px(u), py(f(u))) for u in grid), color, 2.2, dash)
path(f"M{px(0)} {py(0) - 1.5}H{px(1)}V{py(1)}", RED, 2.2, "10 3 2 3")
text(px(0.03), py(0.86), "solid sphere: shaded area", "start", GREEN)
text(px(0.03), py(0.79), "= 2/5", "start", GREEN)
out.append(f'<text transform="translate({px(0.5) + 10:.1f} {py(0.5) + 11:.1f}) rotate(-41.7)" '
           f'text-anchor="middle" fill="{BLUE}">disc 1/2</text>')
text(px(0.60) + 6, py(0.28), "shell 2/3", "start", OCHRE)
text(px(0.60) + 6, py(0.05), "ring 1", "start", RED)
text((X0 + X1) / 2, Y0 + 38, f"({it('r')} / {it('R')})²", "middle")
out.append(f'<text transform="translate(306 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">'
           f'fraction of the mass within {it("r")} of the axis</text>')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
