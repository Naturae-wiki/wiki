"""Assignment of bonding electrons and resulting oxidation numbers in ethanol and ethanoic acid.

Used by general-chemistry/chemical-reactions/oxidation-numbers. The numbers are computed from the
bonds, the Pauling electronegativities and the valence electrons, not typed in.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

CHI = {"H": 2.20, "C": 2.55, "O": 3.44}
VAL = {"H": 1, "C": 4, "O": 6}
S = 62  # bond length in the drawing

# atoms: element, grid x, grid y (up); bonds: i, j, order; lone pairs on O: directions
ETHANOL = ([("C", 1, 0), ("C", 2, 0), ("O", 3, 0), ("H", 0, 0), ("H", 1, 1), ("H", 1, -1),
            ("H", 2, 1), ("H", 2, -1), ("H", 4, 0)],
           [(0, 1, 1), (1, 2, 1), (0, 3, 1), (0, 4, 1), (0, 5, 1), (1, 6, 1), (1, 7, 1), (2, 8, 1)],
           [(2, 0, 1), (2, 0, -1)])
ACID = ([("C", 1, 0), ("C", 2, 0), ("O", 3, 0), ("H", 0, 0), ("H", 1, 1), ("H", 1, -1),
         ("O", 2, 1), ("H", 4, 0)],
        [(0, 1, 1), (1, 2, 1), (0, 3, 1), (0, 4, 1), (0, 5, 1), (1, 6, 2), (2, 7, 1)],
        [(2, 0, 1), (2, 0, -1), (6, -1, 0), (6, 1, 0)])

fig = Svg(660, 330)


def dots(x, y, nx, ny, n, color):
    for k in range(n):
        o = (k - (n - 1) / 2) * 7
        fig.circle(x + o * nx, y + o * ny, 2.6, color, "none", 0)


def draw(mol, x0, y0, title, targets):
    atoms, bonds, lone = mol
    P = [(x0 + S * x, y0 - S * y) for _, x, y in atoms]
    owned = [0] * len(atoms)
    for i, j, order in bonds:
        a, b = atoms[i][0], atoms[j][0]
        (x1, y1), (x2, y2) = P[i], P[j]
        ux, uy = (x2 - x1) / S, (y2 - y1) / S
        fig.line(x1 + 13 * ux, y1 + 13 * uy, x2 - 13 * ux, y2 - 13 * uy, "#d9cfbd", 9)
        if a == b:
            owned[i] += order
            owned[j] += order
            for t in (18, S - 18):
                dots(x1 + t * ux, y1 + t * uy, -uy, ux, order, BLUE)
        else:
            w = i if CHI[a] > CHI[b] else j
            owned[w] += 2 * order
            t = 18 if w == i else S - 18
            dots(x1 + t * ux, y1 + t * uy, -uy, ux, 2 * order, RED)
    for i, dx, dy in lone:
        owned[i] += 2
        dots(P[i][0] + 16 * dx, P[i][1] - 16 * dy, abs(dy), abs(dx), 2, INK)
    ox = [VAL[a[0]] - n for a, n in zip(atoms, owned)]
    assert sum(ox) == 0
    for (el, _, _), (x, y) in zip(atoms, P):
        fig.text(x, y + 6, el, 17)
    for i, name, x, y in targets:
        n = ox[i]
        s = ("+" if n > 0 else "−") + str(abs(n))
        fig.text(x, y, f"{name}: {VAL['C']} − {owned[i]} = {s}", 15, RED, weight="bold")
    fig.text(x0 + 2 * S, 30, title, 16, weight="bold")
    print(title, ox)


X0, X1 = 35 + 2 * S, 375 + 2 * S
draw(ETHANOL, 35, 150, "ethanol", [(0, "CH_3 carbon", X0, 247), (1, "CH_2OH carbon", X0, 269)])
draw(ACID, 375, 150, "ethanoic acid", [(0, "CH_3 carbon", X1, 247), (1, "COOH carbon", X1, 269)])
fig.line(330, 45, 330, 272, "#c9bfae", 1)
dots(60, 299, 1, 0, 2, RED)
fig.text(74, 304, "pair given to one atom", 13.5, anchor="start")
dots(268, 299, 1, 0, 1, BLUE)
fig.text(278, 304, "electron of a C–C bond, shared out", 13.5, anchor="start")
dots(530, 299, 1, 0, 2, INK)
fig.text(544, 304, "lone pair", 13.5, anchor="start")
fig.save(__file__)
