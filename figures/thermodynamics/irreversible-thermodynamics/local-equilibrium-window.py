"""The window of cell sizes for which local equilibrium makes sense.

Air at 300 K and 1 atm with a temperature gradient of 1000 K/m. A cell of side a must hold many
molecules (relative fluctuations 1/sqrt(N) small) and yet be nearly uniform (a |grad T| / T small).
Used by content/thermodynamics/irreversible-thermodynamics/local-equilibrium.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/irreversible-thermodynamics/local-equilibrium-window.py
"""
from math import hypot, log10, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def text(x, y, s, anchor="start", color=INK, size=12, rot=None):
    """Text at a pixel position; rot turns it about that point."""
    turn = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}"{turn}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}"{style}/>')


def curve(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def dot(x, y, color=INK, r=4.5):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def head(x, y, dx, dy, color=INK, s=8):
    """Arrowhead with its tip at (x, y), pointing along (dx, dy)."""
    n = hypot(dx, dy)
    a, b = dx / n * s, dy / n * s
    out.append(f'<polygon points="{x:.1f},{y:.1f} {x - a - b * .45:.1f},{y - b + a * .45:.1f} '
               f'{x - a + b * .45:.1f},{y - b - a * .45:.1f}" fill="{color}"/>')


def write(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
           f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([svg, *out, "</svg>"]) + "\n",
                                                  encoding="utf-8")

K_B, T, P, GRAD, MFP = 1.380649e-23, 300.0, 101325.0, 1000.0, 68e-9
N_DENS = P / (K_B * T)
X0, X1, Y0, Y1 = 78, 630, 300, 30      # plot box in pixels
LA0, LA1, LV0, LV1 = -8.0, -2.0, -8.0, 0.0


def px(a):
    return X0 + (log10(a) - LA0) / (LA1 - LA0) * (X1 - X0)


def py(v):
    return Y0 - (log10(v) - LV0) / (LV1 - LV0) * (Y0 - Y1)


def fluct(a):
    return 1 / sqrt(N_DENS * a ** 3)


def spread(a):
    return a * GRAD / T


a_lo, a_hi = (1e6 / N_DENS) ** (1 / 3), 1e-3 * T / GRAD     # both errors below 0.1 %
out.append(f'<rect x="{px(a_lo):.1f}" y="{Y1}" width="{px(a_hi) - px(a_lo):.1f}" '
           f'height="{Y0 - Y1}" fill="{GREEN}" fill-opacity="0.14"/>')
text((px(a_lo) + px(a_hi)) / 2, 50, "usable cells: both below 0.1 %", "middle", GREEN)
path(f"M{X0} {Y1}V{Y0}H{X1}")
path(f"M{X0} {py(1e-3):.1f}H{X1}", INK, 0.8, "2 4")
text(X1, py(1e-3) - 6, "0.1 %", "end")
for a, s in ((-8, "10 nm"), (-7, "100 nm"), (-6, "1 µm"), (-5, "10 µm"), (-4, "100 µm"),
             (-3, "1 mm"), (-2, "1 cm")):
    path(f"M{px(10 ** a):.1f} {Y0}v5")
    text(px(10 ** a), Y0 + 19, s, "middle")
for v, s in ((0, "1"), (-2, "10⁻²"), (-4, "10⁻⁴"), (-6, "10⁻⁶"), (-8, "10⁻⁸")):
    path(f"M{X0} {py(10 ** v):.1f}h-5")
    text(X0 - 9, py(10 ** v) + 4, s, "end")
a0 = N_DENS ** (-1 / 3)                                     # one molecule per cell
a1 = (1e16 / N_DENS) ** (1 / 3)                             # fluctuations of 1e-8
curve([(px(1e-8), py(fluct(1e-8))), (px(a1), py(1e-8))], RED, 2.2)
curve([(px(1e-8), py(spread(1e-8))), (px(1e-2), py(spread(1e-2)))], BLUE, 2.2, "8 4")
path(f"M{px(MFP):.1f} {Y0}V{Y1 + 34}", OCHRE, 1.8, "3 3")
text(px(MFP), Y1 + 26, "mean free path", "middle", OCHRE)
text(px(1.1e-5), py(3.5e-7), "fluctuations", "end", RED)
text(px(1.1e-5), py(3.5e-7) + 16, "1/√N", "end", RED)
text(px(1e-2), py(1.2e-4), "change of T across", "end", BLUE)
text(px(1e-2), py(1.2e-4) + 16, "the cell, a|∇T|/T", "end", BLUE)
text((X0 + X1) / 2, Y0 + 42, "side of the cell, a", "middle")
text(18, (Y0 + Y1) / 2, "relative size", "middle", rot=-90)
write(660, 352)
