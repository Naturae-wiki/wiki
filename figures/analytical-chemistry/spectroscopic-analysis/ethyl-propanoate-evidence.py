"""Ethyl propanoate with the proton and carbon shifts of each position, two long-range
correlations to the carbonyl carbon and the bond whose cleavage gives the ion of m/z 57.

Used by content/analytical-chemistry/spectroscopic-analysis/structure-determination.md
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from chemistry import Svg, BLUE, RED, INK

ATOMS = [('', -2.26, -0.22), ('', -1.35, 0.2), ('O', -0.53, -0.38), ('', 0.38, 0.04),
         ('O', 0.47, 1.03), ('', 1.19, -0.54), ('', 2.1, -0.13)]
BONDS = [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 2), (3, 5, 1), (5, 6, 1)]

fig = Svg(660, 330, font=14)
P = fig.molecule(ATOMS, BONDS, 330, 150, scale=100)


def label(i, dx, dy, group, proton, carbon):
    x, y = P[i][0] + dx, P[i][1] + dy
    fig.text(x, y, group, weight="bold")
    fig.text(x, y + 18, proton)
    fig.text(x, y + 36, carbon, color=BLUE)


label(0, -5, 32, "CH_3", "H 1.26, triplet", "C 14")
label(1, -35, -62, "OCH_2", "H 4.12, quartet", "C 60")
label(3, 12, 62, "C=O", "no H", "C 174")
label(5, 62, 32, "CH_2", "H 2.32, quartet", "C 28")
label(6, 20, -62, "CH_3", "H 1.14, triplet", "C 9")
x1, y1, x3, y3, x6, y6 = *P[1], *P[3], *P[6]
fig.curved(x1 + 8, y1 - 8, (x1 + x3) / 2, y1 - 75, x3 - 7, y3 - 9, RED)
fig.curved(x6 - 8, y6 - 8, (x6 + x3) / 2 + 5, y6 - 85, x3 + 12, y3 - 5, RED)
mx, my = (P[2][0] + x3) / 2 + 6, (P[2][1] + y3) / 2
fig.line(mx - 9, my - 22, mx + 12, my + 28, INK, 1.6, "5 4")
fig.text(mx - 35, my + 75, "cleavage: m/z 57", anchor="end")
fig.line(mx - 32, my + 68, mx + 8, my + 32, INK, 1)
fig.text(330, 318, "curved arrows: from the protons to a carbon two or three bonds away", color=RED)
fig.save(__file__)
