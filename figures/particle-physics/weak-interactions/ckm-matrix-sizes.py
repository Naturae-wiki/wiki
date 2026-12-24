"""Sizes of the CKM matrix elements, as a matrix and as transitions between quarks.

Left: squares whose area is proportional to |V_ij|. Right: the same nine numbers as lines between
the quarks of charge +2/3 and -1/3; the style of a line gives its power of lambda = 0.225.
Values: global fit of the Particle Data Group (2024 edition), quoted in arXiv:2408.00394.
Used by content/particle-physics/weak-interactions/ckm-matrix.md.
Run: python figures/particle-physics/weak-interactions/ckm-matrix-sizes.py
"""

from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def text(x, y, s, anchor="middle", color=INK, size=12, box=0):
    """Text at (x, y); box > 0 puts a white rectangle of that width behind it."""
    left = {"start": x, "middle": x - box / 2, "end": x - box}[anchor]
    rect = f'<rect x="{left - 2:.1f}" y="{y - 11:.1f}" width="{box + 4}" height="15" fill="#fff"/>'
    return (rect if box else "") + (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
                                    f'fill="{color}" font-size="{size}">{s}</text>')


def line(pts, color=INK, dash="", width=2):
    """Polyline through pixel points."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def save(out, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
            f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" '
            f'fill="{INK}" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text(
        "\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


V = [[0.97435, 0.22501, 0.003732], [0.22487, 0.97349, 0.04183], [0.00858, 0.04111, 0.999118]]
UP, DOWN = "uct", "dsb"
# order of magnitude in lambda -> colour, dash, line width
STYLE = {0: (INK, "", 5), 1: (BLUE, "", 2.5), 2: (GREEN, "8 4", 2), 3: (RED, "2 4", 2)}
ORDER = [[0, 1, 3], [1, 0, 2], [3, 2, 0]]

out = []
CELL, X0, Y0 = 72, 50, 42
for j, d in enumerate(DOWN):
    out.append(text(X0 + CELL * (j + 0.5), Y0 - 10, d, size=14))
for i, u in enumerate(UP):
    out.append(text(X0 - 14, Y0 + CELL * (i + 0.5) + 5, u, size=14))
    for j in range(3):
        cx, cy, side = X0 + CELL * (j + 0.5), Y0 + CELL * i + 30, 50 * sqrt(V[i][j])
        out.append(f'<rect x="{X0 + CELL * j}" y="{Y0 + CELL * i}" width="{CELL}" height="{CELL}" '
                   f'fill="none" stroke="{INK}" stroke-opacity="0.35"/>')
        out.append(f'<rect x="{cx - side / 2:.1f}" y="{cy - side / 2:.1f}" width="{side:.1f}" '
                   f'height="{side:.1f}" fill="{STYLE[ORDER[i][j]][0]}"/>')
        digits = 3 if V[i][j] > 0.01 else 4
        out.append(text(cx, Y0 + CELL * i + 67, f"{V[i][j]:.{digits}f}", size=11))
XS, YU, YD = (360, 470, 580), 75, 215
for i in range(3):
    for j in range(3):
        color, dash, w = STYLE[ORDER[i][j]]
        out.append(line([(XS[i], YU), (XS[j], YD)], color, dash, w))
for x, u, d in zip(XS, UP, DOWN):
    for y, q in ((YU, u), (YD, d)):
        out.append(f'<circle cx="{x}" cy="{y}" r="15" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
        out.append(text(x, y + 5, q, size=14))
out += [text(470, 42, "charge +2/3"), text(470, 251, "charge −1/3")]
for k, (x, s) in enumerate(((322, "≈ 1"), (400, "λ"), (478, "λ²"), (556, "λ³"))):
    color, dash, w = STYLE[k]
    out += [line([(x, 278), (x + 32, 278)], color, dash, w), text(x + 38, 282, s, "start", color)]
save(out, 660, 300)
