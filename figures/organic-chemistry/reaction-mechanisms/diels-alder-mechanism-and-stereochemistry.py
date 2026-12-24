"""Diels-Alder reaction: the three curved arrows, the cis and trans products from the two geometric isomers of a
dienophile, and the endo and exo adducts of cyclopentadiene and maleic anhydride (projections of
force-field geometries). Used by organic-chemistry/reaction-mechanisms/diels-alder-reaction."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

fig = Svg(660, 560)
HEX = [("", 0, 1), ("", -0.87, 0.5), ("", -0.87, -0.5), ("", 0, -1)]
D = 1.75                                             # x of the separated dienophile
PALE = "#d0c7ba"


def mid(a, b, t=0.5):
    return a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])


# 1. mechanism
S = 38
y = 88
p = fig.molecule(HEX + [("", D, -0.5), ("", D, 0.5)], [(0, 1, 2), (1, 2, 1), (2, 3, 2), (4, 5, 2)], 120, y, scale=S)
for k, dx, dy in ((0, 0, -9), (1, -11, 0), (2, -11, 10), (3, 13, 0), (4, 12, 12), (5, 12, -2)):
    fig.text(p[k][0] + dx, p[k][1] + dy, str(k + 1), 13)
a, b = mid(p[0], p[1]), mid(p[1], p[2])
fig.curved(a[0] + 5, a[1] + 8, b[0] + 28, b[1] - 6, b[0] + 4, b[1])
a, b = mid(p[2], p[3]), mid(p[3], p[4])
fig.curved(a[0] + 2, a[1] + 4, a[0] + 26, a[1] + 38, b[0] - 2, b[1] + 6)
a, b = mid(p[4], p[5]), mid(p[5], p[0])
fig.curved(a[0] - 7, a[1], a[0] - 28, a[1] - 8, b[0] + 2, b[1] + 5)
fig.arrow(214, y, 254, y)
RING = HEX + [("", 0.87, -0.5), ("", 0.87, 0.5)]
AR = [(0, 1, "a"), (1, 2, "a"), (2, 3, "a"), (4, 5, "a"), (3, 4, "dash"), (5, 0, "dash")]
fig.molecule(RING, AR, 320, y, scale=S)
fig.text(320, 148, "transition state", 13, italic=True)
fig.arrow(386, y, 426, y)
q = fig.molecule(RING, [(0, 1, 1), (1, 2, 2), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 0, 1)], 490, y, scale=S)
fig.line(*q[3], *q[4], RED, 3)
fig.line(*q[5], *q[0], RED, 3)
fig.text(545, 78, "2 new σ bonds", 13, RED, "start")
fig.text(545, 98, "1 new π bond", 13, anchor="start")
fig.line(14, 162, 646, 162, PALE, 1)

# 2. stereospecificity
S = 30
fig.text(330, 183, "The geometry of the dienophile is kept", 14, weight="bold")
G, GL = "CO_2H", "<HO_2C"
for x, name, sub, kinds in ((20, "cis", [(G, 0.87, -1), (G, 0.87, 1)], ("wedge", "wedge")),
                            (345, "trans", [(G, 0.87, -1), (GL, -0.87, 1)], ("hash", "wedge"))):
    cx = x + (45 if name == "cis" else 65)
    fig.molecule([("", 0, -0.5), ("", 0, 0.5)] + sub, [(0, 1, 2), (0, 2, 1), (1, 3, 1)], cx, 238, scale=S)
    fig.arrow(x + 128, 238, x + 174, 238)
    fig.text(x + 150, 229, "diene", 13)
    fig.molecule(RING + [(G, 1.74, -1), (G, 1.74, 1)],
                 [(0, 1, 1), (1, 2, 2), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 0, 1), (4, 6, kinds[0]), (5, 7, kinds[1])],
                 x + 230, 238, scale=S)
    fig.text(cx + 8, 300, name, 14, BLUE)
    fig.text(x + 230, 300, name + (" (meso)" if name == "cis" else " (racemic)"), 14, BLUE)
fig.line(14, 314, 646, 314, PALE, 1)

# 3. endo and exo adducts: O, C(=O), O, C(=O), O, C, C, bridgehead, CH=, =CH, bridgehead, CH2
fig.text(330, 336, "Cyclopentadiene + maleic anhydride: two orientations", 14, weight="bold")
ENDO = [(0.06, -2.45), (0.42, -1.82), (0.8, -1.86), (1.12, -1.05), (1.47, -0.89), (1.0, -0.38), (0.52, -0.92),
        (-0.35, -0.39), (-0.92, -0.43), (-0.5, 0.03), (0.35, 0.39), (0, 0.57)]
EXO = [(1.0, -1.29), (1.14, -0.96), (1.9, -0.53), (1.84, -0.19), (2.41, 0.27), (0.97, -0.42), (0.49, -0.95),
       (-0.35, -0.39), (-0.93, -0.43), (-0.51, 0.03), (0.35, 0.39), (0, 0.57)]
BONDS = [(0, 1), (1, 2), (2, 3), (3, 4), (3, 5), (5, 6), (6, 1), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 7), (5, 10)]
NEW = [(5, 10), (6, 7)]


def adduct(atoms, x, y, s):
    pos = [(x + s * u, y - s * v) for u, v in atoms]
    for i, j in BONDS:
        red = (i, j) in NEW
        (x1, y1), (x2, y2) = pos[i], pos[j]
        d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
        g1, g2 = (9 if i in (0, 2, 4) else 0), (9 if j in (0, 2, 4) else 0)
        x1, y1, x2, y2 = x1 + g1 * (x2 - x1) / d, y1 + g1 * (y2 - y1) / d, x2 - g2 * (x2 - x1) / d, y2 - g2 * (y2 - y1) / d
        fig.line(x1, y1, x2, y2, RED if red else INK, 3 if red else 1.8)
        if (i, j) in ((8, 9), (0, 1), (3, 4)):         # second line of the double bonds
            nx, ny = -(y2 - y1) / d * 4.5, (x2 - x1) / d * 4.5
            if (i, j) in ((8, 9), (3, 4)):
                nx, ny = -nx, -ny
            fig.line(x1 + nx, y1 + ny, x2 + nx, y2 + ny, INK, 1.8)
    for k in (0, 2, 4):
        fig.text(pos[k][0], pos[k][1] + 5, "O", 14)
    return pos


for atoms, x, name, l1, l2, color in ((ENDO, 110, "endo: major", "C=O groups under", "the new C=C bond", GREEN),
                                      (EXO, 436, "exo: minor", "C=O groups away from", "it, on the CH_2 side", BLUE)):
    p = adduct(atoms, x, 397, 60)
    fig.text(x, p[11][1] - 8, "CH_2", 13)
    fig.text(p[8][0] - 8, p[8][1] - 8, "C=C", 13, anchor="end")
    tx = x + 110 if name[1] == "n" else x + 70
    ty = 384 if name[1] == "n" else 498
    fig.text(tx, ty, name, 14, color, "start", weight="bold")
    fig.text(tx, ty + 19, l1, 13, anchor="start")
    fig.text(tx, ty + 37, l2, 13, anchor="start")
fig.save(__file__)
