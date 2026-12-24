"""Velocity profiles of the two exact flows.

Left: Poiseuille flow in a pipe, v = 2 v_m (1 - r^2/R^2), with the forces on a cylinder of fluid:
pressure on its ends and friction on its side. Right: flow between a plate at rest and a plate
moving at speed U, v/U = s + 3 K s (1 - s) with s = y/h and K = G h^2 / (6 eta U), for a pressure
gradient that opposes (K = -1), is absent (K = 0) or helps (K = +1).
Used by content/fluid-dynamics/viscous-fluids/poiseuille-and-couette-flow.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/fluid-dynamics/viscous-fluids/poiseuille-and-couette-profiles.py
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


W, H = 660, 320
out = [text(150, 20, "Pipe driven by pressure"), text(505, 20, "Between plates, one moving")]

# --- Left: pipe, axis at CY ---
X0, X1, CY, RP = 25, 295, 150, 85
for s in (-1, 1):
    out.append(area([(X0, CY + s * RP), (X1, CY + s * RP), (X1, CY + s * (RP + 9)), (X0, CY + s * (RP + 9))], INK, 0.3))
    out.append(line([(X0, CY + s * RP), (X1, CY + s * RP)], INK, 2))
out.append(line([(X0, CY), (X1, CY)], INK, 1, "9 4 2 4"))
PX, VM = 190, 85                        # base of the profile and speed on the axis, pixels
out.append(line([(PX, CY - RP), (PX, CY + RP)], INK, 1))
out.append(line([(PX + VM * (1 - (i / 20 - 1) ** 2), CY - RP * (i / 20 - 1)) for i in range(41)], BLUE, 2.4))
for s in (-0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75):
    out.append(arrow(PX, CY + s * RP, PX + VM * (1 - s * s), CY + s * RP, BLUE, 1.5))
L, R, RC = 68, 142, 40                  # the cylinder of fluid
out.append(area([(L, CY - RC), (R, CY - RC), (R, CY + RC), (L, CY + RC)], OCHRE, 0.35, INK))
out.append(arrow(L - 40, CY, L, CY, INK, 3) + arrow(R + 26, CY, R, CY, INK, 3))
out.append(text(L - 21, CY - 10, "p₁") + text(R + 16, CY - 10, "p₂"))
for s in (-1, 1):
    y = CY + s * (RC + 7)
    out.append(arrow(R - 8, y, L + 8, y, RED, 2.6))
out.append(text((L + R) / 2, CY + RC + 27, "friction", RED))
out.append(line([(105, CY), (105, CY - RC)], INK, 1.2) + text(113, CY - 15, "r", anchor="start"))
out.append(text(150, 272, "speed on the axis:") + text(150, 290, "twice the mean speed"))

# --- Right: Couette with pressure gradient ---
A0, A1, B, T = 400, 640, 235, 65        # v/U from -0.5 to 1.4


def q(v, s):
    return A0 + (A1 - A0) * (v + 0.5) / 1.9, B - (B - T) * s


out.append(area([(A0, B), (A1, B), (A1, B + 9), (A0, B + 9)], INK, 0.3) + line([(A0, B), (A1, B)], INK, 2))
out.append(area([(A0, T), (A1, T), (A1, T - 9), (A0, T - 9)], INK, 0.3) + line([(A0, T), (A1, T)], INK, 2))
out.append(arrow(540, T - 19, 600, T - 19, INK, 2.2) + text(607, T - 15, "U", anchor="start"))
out.append(line([q(0, 0), q(0, 1)], INK, 1))
for k, color, dash, lab, s in ((1, RED, "", "helped", 0.62), (0, INK, "7 4", "none", 0.36), (-1, BLUE, "2 3", "opposed", 0.5)):
    out.append(line([q(i / 40 + 3 * k * (i / 40) * (1 - i / 40), i / 40) for i in range(41)], color, 2.4, dash))
out.append(text(q(1.2, 0.17)[0], q(0, 0.17)[1], "helped", RED))
out.append(text(q(0.44, 0.53)[0], q(0, 0.55)[1], "none", INK, "end"))
out.append(text(q(-0.08, 0.72)[0], q(0, 0.72)[1], "opposed", BLUE, "end"))
for v in (0, 0.5, 1):
    x, _ = q(v, 0)
    out.append(line([(x, B + 9), (x, B + 14)], INK, 1.2) + text(x, B + 28, f"{v:g}"))
out.append(text(520, B + 48, "speed v / U"))
out.append(text(520, B + 72, "labels: effect of the pressure gradient"))
out.append(text(A0 - 10, T + 5, "y = h", anchor="end") + text(A0 - 10, B + 5, "y = 0", anchor="end"))
write(out)
