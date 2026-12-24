"""Left: first ionisation energies of the noble gases against that of O2. Right: three-centre four-electron bond in XeF2.

Data (kJ/mol): Python package mendeleev for the atoms; 1165 for O2. Levels of the three-orbital model: alpha + sqrt(2) beta,
alpha, alpha - sqrt(2) beta; the lobes are drawn with areas proportional to the squared coefficients (1/4, 1/2, 1/4 and 1/2, 0, 1/2).
Used by inorganic-chemistry/main-group-elements/noble-gases.
"""
import sys
from math import sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

I1 = {"He": 2372, "Ne": 2081, "Ar": 1521, "Kr": 1351, "Xe": 1170, "Rn": 1037}
fig = Svg(660, 370)
fig.text(150, 22, "First ionisation energy / (kJ/mol)", 14, weight="bold")


def y(v):
    return 320 - v * 0.112


for i, (k, v) in enumerate(I1.items()):
    x = 22 + i * 44
    c = RED if k == "Xe" else BLUE
    fig.rect(x, y(v), 36, y(0) - y(v), fill="#ead2cb" if k == "Xe" else "#d3dfe7", stroke=c)
    fig.text(x + 18, y(v) + (18 if k == "Rn" else -7), str(v), 13)
    fig.text(x + 18, 340, k, 15, weight="bold")
fig.line(14, y(0), 290, y(0), INK, 1.4)
fig.line(14, y(1165), 290, y(1165), INK, 1.4, "6 4")
fig.text(216, 110, "dashed: O_2, 1165", 13)
fig.arrow(236, 116, 280, y(1165) - 3, INK, 1.2)

fig.line(306, 20, 306, 355, "#c9c0b3", 1)
fig.text(484, 22, "XeF_2: one p orbital on each atom", 14, weight="bold")
XS = (450, 532, 614)


def p_orbital(cx, cy, c):
    """Two lobes along the axis; the dark one is on the right for c > 0. Area proportional to c^2."""
    a, b = 21 * abs(c) / 0.7071, 14 * abs(c) / 0.7071
    for side in (-1, 1):
        dark = side * c > 0
        fig.raw(f'<ellipse cx="{cx + side * (a + 1):.1f}" cy="{cy}" rx="{a:.1f}" ry="{b:.1f}" '
                f'fill="{BLUE if dark else "#fbf8f2"}" stroke="{BLUE}" stroke-width="1.4"/>')


r = sqrt(0.5)
LEVELS = [(-1, "antibonding", "empty", (0.5, r, 0.5)), (0, "nonbonding", "2 electrons", (r, 0, -r)),
          (1, "bonding", "2 electrons", (-0.5, r, -0.5))]
for s, name, occ, coef in LEVELS:
    cy = 185 + s * 88
    fig.line(322, cy, 386, cy, INK, 2.4)
    if occ != "empty":
        fig.arrow(346, cy + 13, 346, cy - 15, RED, 1.6)
        fig.arrow(361, cy - 13, 361, cy + 15, RED, 1.6)
    fig.text(354, cy + 32, name, 13)
    fig.text(354, cy - 22, occ, 13, RED if occ != "empty" else INK)
    fig.line(XS[0] - 40, cy, XS[2] + 40, cy, "#c9c0b3", 1)
    for cx, c in zip(XS, coef):
        if c:
            p_orbital(cx, cy, c)
        else:
            fig.circle(cx, cy, 2.5, fill=INK)
for cx, k in zip(XS, ("F", "Xe", "F")):
    fig.text(cx, 340, k, 15, weight="bold")
fig.save(__file__)
