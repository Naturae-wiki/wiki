"""Two contextuality scenarios.

Left: compatibility graph of the five spin-1 projectors of the pentagon inequality, with a best
noncontextual marking (two 1s) and the quantum probability of each. Right: the Peres-Mermin square.
Used by content/quantum-mechanics/foundations-and-interpretations/contextuality.md.
Run: python figures/quantum-mechanics/foundations-and-interpretations/contextuality-pentagon-square.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, color=INK, anchor="middle", size=12, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" '
               f'font-size="{size}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, extra=""):
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="none"{extra}/>')


# --- Left: pentagon. Neighbours are orthogonal, so at most one of the two can be marked 1. ---
theta2 = cos(pi / 5) / (1 + cos(pi / 5))  # cos^2 of the angle between each axis and the symmetry axis
CX, CY, R = 160, 165, 88
V = [(CX + R * sin(2 * pi * k / 5), CY - R * cos(2 * pi * k / 5)) for k in range(5)]
MARK = [1, 0, 1, 0, 0]
assert all(MARK[k] * MARK[(k + 1) % 5] == 0 for k in range(5))
path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in V) + "Z", INK, 1.6)
for k, (x, y) in enumerate(V):
    fill, col = (BLUE, "white") if MARK[k] else ("white", INK)
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>')
    text(x, y + 5, MARK[k], col, size=14)
    dx, dy = sin(2 * pi * k / 5), -cos(2 * pi * k / 5)
    text(x + 29 * dx, y + 26 * dy + 5, f"P{'₁₂₃₄₅'[k]}")
text(CX, 24, "Pentagon: five yes/no tests", extra=' font-weight="bold"')
text(CX, 160, "each side:", size=11)
text(CX, 175, "a compatible pair", size=11)
text(CX, 282, "fixed marks: sum of the five ≤ 2")
text(CX, 302, f"quantum: 5 × {theta2:.3f} = {5 * theta2:.3f}", RED)

# --- Right: square of two-spin observables ---
X0, Y0, CW, CH = 370, 52, 76, 52
CELLS = [["X⊗1", "1⊗X", "X⊗X"], ["1⊗Y", "Y⊗1", "Y⊗Y"], ["X⊗Y", "Y⊗X", "Z⊗Z"]]
text(X0 + 1.5 * CW, 24, "Square: nine two-spin observables", extra=' font-weight="bold"')
for i, row in enumerate(CELLS):
    for j, c in enumerate(row):
        out.append(f'<rect x="{X0 + j * CW}" y="{Y0 + i * CH}" width="{CW}" height="{CH}" fill="none" '
                   f'stroke="{INK}"/>')
        text(X0 + (j + 0.5) * CW, Y0 + (i + 0.5) * CH + 5, c, size=14)
    text(X0 + 3 * CW + 10, Y0 + (i + 0.5) * CH + 5, "= +1", BLUE, "start")
    text(X0 + (i + 0.5) * CW, Y0 + 3 * CH + 20, "= −1" if i == 2 else "= +1", RED if i == 2 else BLUE,
         extra=' font-weight="bold"' if i == 2 else "")
text(X0 + 1.5 * CW, Y0 + 3 * CH + 44, "product of each row (right) and column (below)", size=11)
text(X0 + 1.5 * CW, 282, "fixed values: χ ≤ 4")
text(X0 + 1.5 * CW, 302, "quantum: χ = 6 in every state", RED)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
