"""Coulomb forces: superposition for three charges, and the inverse-square dependence.

Left: the worked example of the page (q1 = +3 nC at the origin, q2 = -2 nC at x = 4 cm,
q3 = +5 nC at y = 3 cm), with the two forces on q3 and their sum computed and drawn to scale.
Right: F(r)/F(r0) = (r0/r)^2 with the points r = r0, 2 r0, 3 r0 marked.
Used by content/electromagnetism/electrostatics-in-vacuum/coulombs-law.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electrostatics-in-vacuum/coulomb-force-superposition.py
"""
from math import hypot, pi
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330
K = 1 / (4 * pi * 8.8541878188e-12)
CHARGES = [(0.0, 0.0, 3e-9), (0.04, 0.0, -2e-9)]   # x (m), y (m), charge (C)
X3, Y3, Q3 = 0.0, 0.03, 5e-9
CM = 45.0                                          # pixels per centimetre
N = 8.8e5                                          # pixels per newton
OX, OY = 62, 285                                   # pixel position of the origin


def force(x, y, q):
    """Force (N) on q3 due to the charge q at (x, y)."""
    dx, dy = X3 - x, Y3 - y
    f = K * q * Q3 / hypot(dx, dy) ** 3
    return f * dx, f * dy


def arrow(x0, y0, x1, y1, color, dash="", w=2):
    """Line from (x0, y0) to (x1, y1) with a filled head at the end."""
    d = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    bx, by = x1 - 10 * ux, y1 - 10 * uy
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="{w}"{style}/>'
            f'<polygon points="{x1:.1f},{y1:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} '
            f'{bx + 4 * uy:.1f},{by - 4 * ux:.1f}" fill="{color}"/>')


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def charge(x, y, color, sign):
    v = f"M{x} {y - 5}v10" if sign > 0 else ""
    return (f'<circle cx="{x}" cy="{y}" r="11" fill="{color}"/>'
            f'<path d="M{x - 5} {y}h10{v}" stroke="#fff" stroke-width="2"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: geometry and forces ---
x2, y3 = OX + 4 * CM, OY - 3 * CM
out.append(f'<path d="M{OX} {OY}H{x2}L{OX} {y3}Z" fill="none" stroke="{INK}" stroke-dasharray="2 4"/>')
forces = [force(*c) for c in CHARGES]
fx, fy = sum(f[0] for f in forces), sum(f[1] for f in forces)
tips = [(OX + f[0] * N, y3 - f[1] * N) for f in forces]
rx, ry = OX + fx * N, y3 - fy * N
out.append(f'<path d="M{tips[0][0]:.1f} {tips[0][1]:.1f}L{rx:.1f} {ry:.1f}L{tips[1][0]:.1f} {tips[1][1]:.1f}" '
           f'fill="none" stroke="{INK}" stroke-width="0.8"/>')
out.append(arrow(OX, y3, *tips[0], BLUE, "6 3"))
out.append(arrow(OX, y3, *tips[1], BLUE, "6 3"))
out.append(arrow(OX, y3, rx, ry, RED, w=3))
out += [charge(OX, OY, RED, 1), charge(OX + 180, OY, BLUE, -1), charge(OX, y3, RED, 1)]
out.append(text(OX + 11, tips[0][1], "push from +3 nC", BLUE))
out.append(text(tips[1][0] + 8, tips[1][1] + 2, "pull from −2 nC", BLUE))
out.append(text(rx + 8, ry + 16, "sum, 1.31 × 10⁻⁴ N", RED))
out.append(text(OX, OY + 30, "+3 nC", anchor="middle"))
out.append(text(x2, OY + 30, "−2 nC", anchor="middle"))
out.append(text(OX - 16, y3 + 5, "+5 nC", anchor="end"))
out.append(text(OX - 8, OY - 60, "3 cm", anchor="end"))
out.append(text(OX + 90, OY + 18, "4 cm", anchor="middle"))
out.append(text(OX + 108, OY - 74, "5 cm"))

# --- Right: inverse square ---
X0, X1, YB, YT = 392, 640, 280, 30


def px(u):
    return X0 + u / 4 * (X1 - X0)


def py(f):
    return YB - f / 1.6 * (YB - YT)


out.append(f'<path d="M{X0} {YT}V{YB}H{X1}" fill="none" stroke="{INK}"/>')
ticks = "".join(f"M{px(u):.1f} {YB}v4" for u in range(5)) + "".join(f"M{X0} {py(f):.1f}h-4" for f in (0, .5, 1, 1.5))
out.append(f'<path d="{ticks}" stroke="{INK}"/>')
us = [0.791 + i * (4 - 0.791) / 60 for i in range(61)]
pts = " ".join(f"{px(u):.1f},{py(1 / u ** 2):.1f}" for u in us)
out.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2.2"/>')
for u, lab in ((1, "1"), (2, "1/4"), (3, "1/9")):
    out.append(f'<path d="M{px(u):.1f} {YB}V{py(1 / u ** 2):.1f}" stroke="{INK}" stroke-dasharray="3 3"/>')
    out.append(f'<circle cx="{px(u):.1f}" cy="{py(1 / u ** 2):.1f}" r="4.5" fill="{RED}"/>')
    out.append(text(px(u) + 8, py(1 / u ** 2) - 7, lab))
for u in range(5):
    out.append(text(px(u), YB + 18, str(u), anchor="middle"))
for f in (0, .5, 1, 1.5):
    out.append(text(X0 - 8, py(f) + 4.5, f"{f:g}", anchor="end"))
out.append(text((X0 + X1) / 2, YB + 38, 'distance r / r₀', anchor="middle"))
out.append(f'<text transform="translate(352 {(YB + YT) / 2}) rotate(-90)" text-anchor="middle">'
           'force relative to its value at r₀</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
