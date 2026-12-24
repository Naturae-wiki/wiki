"""Viscous stress as transport of momentum.

Left: parallel flow with a concave velocity profile. The layer above drags the box forwards, the
layer below holds it back; the two stresses eta dv/dy differ because the profile is curved.
Right: exact solution v = U erfc(y / (2 sqrt(nu t))) for water (nu = 1.0e-6 m^2/s) above a plate
that starts to move at speed U at t = 0.
Used by content/fluid-dynamics/viscous-fluids/navier-stokes-equations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/fluid-dynamics/viscous-fluids/viscous-stress-and-momentum-diffusion.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py


def text(x, y, s, color=INK, anchor="middle", size=13):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def line(pts, color=INK, w=1.5, dash=""):
    """Open polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}"{d}/>'


def area(pts, color, opacity=0.2, stroke="none"):
    """Filled polygon."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{color}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="1.5"/>'


def arrow(x0, y0, x1, y1, color=INK, w=2, dash=""):
    """Arrow from (x0, y0) to (x1, y1) with a filled head at the end."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * ux, y1 - 8 * uy
    head = [(x1, y1), (bx - 3.5 * uy, by + 3.5 * ux), (bx + 3.5 * uy, by - 3.5 * ux)]
    return line([(x0, y0), (bx, by)], color, w, dash) + area(head, color, 1)


def write(parts):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}" stroke-linejoin="round">\n')
    Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(parts) + "\n</svg>\n", encoding="utf-8")


W, H = 660, 350
out = [text(170, 20, "Drag on the two faces of a box"), text(500, 20, "Water above a plate set in motion")]

# --- Left: v(y) = V (2 s - s^2), s = y / h, with a box between s0 and s1 ---
X0, Y0, HP, VP = 75, 300, 240, 200      # origin, height of the layer and top speed in pixels


def prof(s):
    return VP * (2 * s - s * s)


out.append(line([(X0 - 12, Y0), (300, Y0)], INK, 2.5) + line([(X0, Y0), (X0, Y0 - HP)], INK, 1))
out.append("".join(line([(x, Y0), (x - 7, Y0 + 8)], INK, 1) for x in range(X0, 301, 16)))
out.append(line([(X0 + prof(i / 30), Y0 - HP * i / 30) for i in range(31)], BLUE, 2.4))
for s in (0.15, 0.85, 1.0):
    out.append(arrow(X0, Y0 - HP * s, X0 + prof(s), Y0 - HP * s, BLUE, 1.3))
S0, S1 = 0.32, 0.62
T, B, L, R = Y0 - HP * S1, Y0 - HP * S0, 110, 165
out.append(area([(L, T), (R, T), (R, B), (L, B)], OCHRE, 0.3, INK))
K = 45                                  # pixels per unit of dv/ds / VP
MID = (L + R) / 2
out.append(arrow(MID, T - 6, MID + K * 2 * (1 - S1), T - 6, GREEN, 3))
out.append(arrow(MID, B + 7, MID - K * 2 * (1 - S0), B + 7, RED, 3))
out.append(text(MID + K * 2 * (1 - S1) + 5, T - 2, "τ(y + dy)", GREEN, "start"))
out.append(text(106, B + 25, "τ(y)", RED))
out.append(text(185, 330, "wall at rest"))

# --- Right: diffusion of momentum ---
PX0, PX1, PY0, PY1, YM, NU = 385, 635, 300, 45, 10.0, 1.0e-6


def q(y, v):
    return PX0 + (PX1 - PX0) * v, PY0 - (PY0 - PY1) * y / YM


out.append(line([(PX0, PY1), (PX0, PY0), (PX1, PY0)], INK, 1.2))
for t, color, dash, lab in ((0.3, GREEN, "2 3", 1.15), (3, RED, "7 4", 3.6), (30, BLUE, "", 7.7)):
    c = [(y, erfc(y * 1e-3 / (2 * sqrt(NU * t)))) for y in (YM * i / 50 for i in range(51))]
    out.append(line([q(y, v) for y, v in c if v > 0.002], color, 2.2, dash))
    x, yy = q(lab, erfc(lab * 1e-3 / (2 * sqrt(NU * t))))
    out.append(text(x + 9, yy, f"t = {t:g} s", color, "start"))
for v in (0, 0.5, 1):
    x, _ = q(0, v)
    out.append(line([(x, PY0), (x, PY0 + 4)], INK, 1.2) + text(x, PY0 + 18, f"{v:g}"))
for y in (0, 2, 4, 6, 8, 10):
    _, yy = q(y, 0)
    out.append(line([(PX0 - 4, yy), (PX0, yy)], INK, 1.2) + text(PX0 - 8, yy + 5, f"{y}", anchor="end"))
out.append(text(510, 338, f"speed v / U"))
out.append(f'<text transform="translate(350 172) rotate(-90)" text-anchor="middle" font-size="13">height above the plate (mm)</text>')
write(out)
