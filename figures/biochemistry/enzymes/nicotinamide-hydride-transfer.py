"""The nicotinamide ring of NAD+ taking up a hydride ion on carbon 4 and becoming NADH.

Used by content/biochemistry/enzymes/enzyme-cofactors.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

RING = [("", -0.866, -0.5), ("", -0.866, 0.5), ("", 0, 1), ("", 0.866, 0.5), ("", 0.866, -0.5),
        ("", 1.732, 1), ("O", 1.732, 2), ("NH_2", 2.598, 0.5), ("R", 0, -2)]
AMIDE = [(4, 6, 1), (6, 7, 2), (6, 8, 1), (0, 9, 1)]
# atom 0 is the nitrogen, 1 to 5 are C6, C5, C4, C3, C2
OX = [("N", 0, -1)] + RING
RED_ = [("N", 0, -1)] + RING + [("H", -0.55, 1.85), ("H", 0.55, 1.85)]
BOX = [(0, 1, 1), (1, 2, 2), (2, 3, 1), (3, 4, 2), (4, 5, 1), (5, 0, 2)] + AMIDE
BRED = [(0, 1, 1), (1, 2, 2), (2, 3, 1), (3, 4, 1), (4, 5, 2), (5, 0, 1)] + AMIDE + [(3, 10, 1), (3, 11, 1)]

fig = Svg(660, 300)
fig.text(140, 26, "NAD^+ (oxidised)", 15, BLUE, weight="bold")
fig.text(500, 26, "NADH (reduced)", 15, RED, weight="bold")
p = fig.molecule(OX, BOX, 150, 150, 44)
fig.text(p[0][0] + 13, p[0][1] + 15, "+", 15)
fig.text(p[3][0] - 6, p[3][1] - 9, "C4", 13, BLUE)
q = fig.molecule(RED_, BRED, 510, 150, 44, colors={11: RED})
fig.text(q[3][0] - 14, q[3][1] + 21, "C4", 13, RED, "start")
fig.equilibrium(275, 150, 385)
fig.text(330, 134, "+ H^−", 16, RED)
fig.text(330, 178, "(H^+ and 2 e^−", 13)
fig.text(330, 196, "from the substrate)", 13)
fig.text(330, 286, "R: ribose, two phosphates, ribose and adenine (not changed by the reaction)", 13)
fig.save(__file__)
