"""The two main resonance forms of a trans peptide bond, with the six coplanar atoms.

Used by content/biochemistry/biomolecules/peptide-bond-and-primary-structure.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, RED, BLUE

LEFT = [("C_α", 0, 0), ("C", 0.95, 0.55), ("O", 0.95, 1.65), ("N", 1.9, 0), ("H", 1.9, -1.1), ("C_α", 2.85, 0.55)]
RIGHT = [("C_α", 0, 0), ("C", 0.95, 0.55), ("O^−", 0.95, 1.65), ("N", 1.9, 0), ("H", 1.9, -1.1), ("C_α", 2.85, 0.55)]

fig = Svg(660, 310)
for x in (22, 378):
    fig.rect(x, 48, 260, 206, stroke=BLUE, width=1.3, rx=8)
a = fig.molecule(LEFT, [(0, 1, 1), (1, 2, 2), (1, 3, 1), (3, 4, 1), (3, 5, 1)], 152, 151, 58)
b = fig.molecule(RIGHT, [(0, 1, 1), (1, 2, 1), (1, 3, 2), (3, 4, 1), (3, 5, 1)], 508, 151, 58, colors={2: RED, 3: RED})
nx, ny = a[3]
fig.text(b[3][0] + 1, b[3][1] - 12, "+", color=RED)
for dx in (-13, -7):                       # lone pair of nitrogen, lower left
    fig.circle(nx + dx, ny + (9 if dx == -13 else 14), 1.8, fill=RED, stroke=RED)
cx, cy = a[1]
fig.curved(nx - 15, ny + 15, nx - 50, ny + 22, (cx + nx) / 2 - 3, (cy + ny) / 2 + 6)
fig.curved(cx - 8, (cy + a[2][1]) / 2, cx - 40, (cy + a[2][1]) / 2 - 14, a[2][0] - 12, a[2][1] - 3)
fig.arrow(296, 151, 364, 151, both=True)
fig.text(152, 34, "no formal charges: larger weight")
fig.text(508, 34, "C=N double bond: blocks rotation")
fig.text(330, 284, "Each frame holds the six atoms that lie in one plane.", color=BLUE)
fig.save(__file__)
