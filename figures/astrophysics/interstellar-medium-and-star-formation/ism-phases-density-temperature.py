"""Phases of the interstellar medium in the density-temperature plane (both axes logarithmic).

Each box spans the typical range of particle density n and temperature T of one phase. On
logarithmic axes a line of constant thermal pressure, n T = const, is a straight line of slope
-1: the dashed line is n T = 3000 K cm^-3. The diffuse phases (cold neutral, warm neutral, warm
ionized, hot ionized) lie along it; molecular clouds and H II regions lie well above it.
Used by content/astrophysics/interstellar-medium-and-star-formation/interstellar-medium-phases.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/astrophysics/interstellar-medium-and-star-formation/ism-phases-density-temperature.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 380
X0, X1, Y0, Y1 = 70, 640, 330, 20        # plot frame in pixels
LN = (-5.0, 7.0)                         # log10 of n in cm^-3
LT = (0.5, 7.5)                          # log10 of T in K
P_OVER_K = 3000.0                        # reference thermal pressure n T, in K cm^-3

# name, n range (cm^-3), T range (K), colour, dash pattern, label offset (dx, dy) and anchor
PHASES = [
    ("hot ionized", (1e-4, 1e-2), (1e6, 1e7), RED, "", (8, 4, "start")),
    ("warm ionized", (0.2, 0.5), (6e3, 1.2e4), OCHRE, "2 3", (-8, -22, "end")),
    ("warm neutral", (0.2, 0.5), (6e3, 1e4), GREEN, "", (-8, 24, "end")),
    ("H II regions", (1e2, 1e4), (6e3, 1.2e4), OCHRE, "7 3", (0, -22, "middle")),
    ("cold neutral", (20, 50), (50, 100), BLUE, "", (-8, 4, "end")),
    ("molecular clouds", (1e2, 1e6), (10, 20), INK, "7 3", (0, -12, "middle")),
]


def px(n):
    return round(X0 + (log10(n) - LN[0]) / (LN[1] - LN[0]) * (X1 - X0))


def py(t):
    return round(Y0 - (log10(t) - LT[0]) / (LT[1] - LT[0]) * (Y0 - Y1))


def sup(e):
    """10 to the power e as SVG text."""
    return "10" + str(e).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M{X0} {Y1}V{Y0}H{X1}"/>']
ticks = "".join(f"M{px(10.0 ** e)} {Y0}v5" for e in range(-4, 7, 2))
ticks += "".join(f"M{X0} {py(10.0 ** e)}h-5" for e in range(1, 8))
out.append(f'<path d="{ticks}"/>')

# Line of constant pressure n T = P_OVER_K, clipped to the frame.
n_a = P_OVER_K / 10 ** LT[1]
n_b = P_OVER_K / 10 ** LT[0]
out.append(f'<path d="M{px(n_a)} {py(P_OVER_K / n_a)}L{px(n_b)} {py(P_OVER_K / n_b)}" '
           f'stroke-dasharray="5 4"/>')

for name, (na, nb), (ta, tb), color, dash, _ in PHASES:
    x, y = px(na), py(tb)
    w, h = max(px(nb) - x, 6), max(py(ta) - y, 6)
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" stroke="{color}" '
               f'stroke-width="2"{style}/>')
out.append("</g>")

for name, (na, nb), (ta, tb), color, dash, (dx, dy, anchor) in PHASES:
    xm = (px(na) + px(nb)) // 2
    ym = (py(ta) + py(tb)) // 2
    x = {"start": px(nb), "end": px(na), "middle": xm}[anchor] + dx
    out.append(f'<text x="{x}" y="{ym + dy}" fill="{color}" text-anchor="{anchor}">{name}</text>')

out.append('<g text-anchor="middle">')
for e in range(-4, 7, 2):
    out.append(f'<text x="{px(10.0 ** e)}" y="{Y0 + 20}">{sup(e)}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 42}">particle density n (cm⁻³)</text>')
out.append(f'<text transform="translate(18 {(Y0 + Y1) // 2}) rotate(-90)">temperature T (K)</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for e in range(1, 8):
    out.append(f'<text x="{X0 - 9}" y="{py(10.0 ** e) + 4}">{sup(e)}</text>')
out.append("</g>")
# Label of the constant-pressure line, placed beside it.
out.append(f'<text x="{px(3.0) + 10}" y="{py(P_OVER_K / 3.0) + 2}">n T = {P_OVER_K:.0f} K cm⁻³'
           f' (constant pressure)</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
