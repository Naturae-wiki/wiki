"""How acid turns the OH group of 2-methylpropan-2-ol into a leaving group: protonation, ionisation, and the two
fates of the carbocation (substitution by chloride, elimination to 2-methylpropene).
Used by organic-chemistry/functional-group-chemistry/alcohols-and-phenols."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 500)
S = 40
ALKYL = [("", 0, 0), ("", -1, 0), ("", 0, 1), ("", 0, -1)]
B3 = [(0, 1, 1), (0, 2, 1), (0, 3, 1)]


def pair(x, y, flat=False):
    for s in (-3.2, 3.2):
        fig.circle(x + (s if flat else 0), y + (0 if flat else s), 1.7, BLUE, BLUE, 0.5)


def tert(x, y, label):
    return fig.molecule(ALKYL + [(label, 1.1, 0)], B3 + [(0, 4, 1)], x, y, scale=S)


def cation(x, y, dx=13, dy=-2):
    p = fig.molecule([("", 0, 0), ("", 0, 1), ("", -0.87, -0.5), ("", 0.87, -0.5)], [(0, 1, 1), (0, 2, 1), (0, 3, 1)], x, y, scale=S)
    fig.text(p[0][0] + dx, p[0][1] + dy, "+", 17, RED, weight="bold")
    return p


# row 1: protonation
y = 86
fig.text(14, 22, "1. Fast, reversible proton transfer", 14, anchor="start", weight="bold")
p = tert(70, y, "OH")
ox, oy = p[4]
pair(ox + 1, oy - 13, True)
fig.text(156, y + 6, "+", 18)
q = fig.molecule([("H", 0, 0), ("OH_2^+", 1.1, 0)], [(0, 1, 1)], 205, y, scale=S)
fig.curved(ox + 3, oy - 19, 140, y - 66, q[0][0] - 2, y - 12)
mx = (q[0][0] + q[1][0]) / 2
fig.curved(mx, y - 4, mx + 12, y - 40, q[1][0] + 1, y - 12)
fig.equilibrium(284, y, 334)
r = tert(400, y, "OH_2")
fig.text(r[4][0] + 1, y - 12, "+", 16, RED, weight="bold")
fig.text(504, y + 6, "+", 18)
fig.text(545, y + 6, "H_2O", 15)

# row 2: ionisation
y = 214
fig.text(14, 150, "2. Slow loss of water, a good leaving group", 14, anchor="start", weight="bold")
p = tert(70, y, "OH_2")
fig.text(p[4][0] + 1, y - 12, "+", 16, RED, weight="bold")
mx = (p[0][0] + p[4][0]) / 2
fig.curved(mx, y + 4, mx + 14, y + 40, p[4][0] + 2, y + 13)
fig.equilibrium(284, y, 334)
cation(400, y)
fig.text(504, y + 6, "+", 18)
fig.text(545, y + 6, "H_2O", 15)

# row 3: two fates
fig.line(14, 262, 646, 262, "#d0c7ba", 1)
y = 352
fig.text(14, 284, "3a. Chloride adds: substitution (S_N1)", 14, anchor="start", weight="bold")
c = cation(60, y, 0, 21)
fig.text(140, y + 8, "Cl^−", 15)
pair(124, y + 2)
fig.curved(119, y - 1, 96, y - 28, c[0][0] + 6, c[0][1] - 10)
fig.arrow(170, y, 212, y)
tert(262, y, "Cl")

fig.line(326, 272, 326, 488, "#d0c7ba", 1)
fig.text(338, 284, "3b. Water takes a proton: elimination (E1)", 14, anchor="start", weight="bold")
A = [("", 0, 0), ("<H_3C", -0.87, 0.5), ("<H_3C", -0.87, -0.5), ("CH_2", 1.05, 0), ("H", 1.05, -1.0)]
B = [(0, 1, 1), (0, 2, 1), (0, 3, 1), (3, 4, 1)]
c = fig.molecule(A, B, 410, y + 6, scale=S)
fig.text(c[0][0] + 1, c[0][1] - 9, "+", 17, RED, weight="bold")
fig.text(c[4][0] + 54, c[4][1] + 32, "OH_2", 15)
pair(c[4][0] + 30, c[4][1] + 27)
fig.curved(c[4][0] + 25, c[4][1] + 27, c[4][0] + 6, c[4][1] + 34, c[4][0] + 1, c[4][1] + 11)
fig.curved(c[3][0] - 3, (c[3][1] + c[4][1]) / 2, c[3][0] - 26, c[4][1] + 2, (c[0][0] + c[3][0]) / 2, c[0][1] + 5)
fig.arrow(498, y, 540, y)
fig.molecule([("", 0, 0), ("", -0.6, 0.8), ("", -0.6, -0.8), ("CH_2", 1.05, 0)],
             [(0, 1, 1), (0, 2, 1), (0, 3, 2)], 592, y, scale=S - 2)
fig.text(592, y + 60, "+  H_3O^+", 15)
fig.text(170, 450, "2-chloro-2-methylpropane", 13)
fig.text(592, 450, "2-methylpropene", 13)
fig.text(330, 488, "Curved arrows show electron pairs; plain line ends are CH_3 groups.", 13, italic=True, box=True)
fig.save(__file__)
