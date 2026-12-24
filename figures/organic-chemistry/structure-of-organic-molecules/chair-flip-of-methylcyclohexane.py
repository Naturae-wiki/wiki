"""The two chairs of methylcyclohexane, projected from a computed three-dimensional chair.
Used by organic-chemistry/structure-of-organic-molecules/cycloalkanes-and-ring-strain."""
import sys
from math import cos, degrees, acos, radians, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

THETA = radians(111)                       # C-C-C angle; bond length = 1
RHO = 2 * sin(THETA / 2) / sqrt(3)         # distance of a carbon from the ring axis
HALF = sqrt(1 - RHO ** 2) / 2              # height above or below the mean plane
TILT = radians(17)                         # the ring is seen from slightly above


def view(p, az):
    x = p[0] * cos(az) - p[1] * sin(az)
    y = p[0] * sin(az) + p[1] * cos(az)
    return x, p[2] * cos(TILT) + y * sin(TILT), y    # screen x, screen y (up), depth


def chair(sign):
    """Carbons 0..5; sign = +1 puts carbon 0 above the mean plane. Returns carbons and up/down substituent ends."""
    C, ax, eq = [], [], []
    for k in range(6):
        a, s = radians(60 * k), sign * (-1) ** k
        c = (RHO * cos(a), RHO * sin(a), s * HALF)
        C.append(c)
        ax.append((c[0], c[1], c[2] + 0.85 * s))
        eq.append((c[0] + 0.80 * cos(a), c[1] + 0.80 * sin(a), c[2] - 0.29 * s))
    return C, ax, eq


def check():
    C, _, _ = chair(1)
    sub = lambda a, b: [i - j for i, j in zip(a, b)]
    dot = lambda a, b: sum(i * j for i, j in zip(a, b))
    cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
    b1, b2, b3 = sub(C[1], C[0]), sub(C[2], C[1]), sub(C[3], C[2])
    n1, n2 = cross(b1, b2), cross(b2, b3)
    print("ring dihedral", round(degrees(acos(dot(n1, n2) / sqrt(dot(n1, n1) * dot(n2, n2)))), 1))


check()
fig = Svg(660, 330)
SC = 68


def draw(cx, cy, sign, axial):
    az = radians(160 * sign)                  # clearest direction for each chair
    C, ax, eq = chair(sign)
    P = lambda p: (cx + SC * view(p, az)[0], cy - SC * view(p, az)[1])
    for k in range(6):                                    # substituents
        for ends, col, dash in ((ax, RED, None), (eq, BLUE, "4 3")):
            (x1, y1), (x2, y2) = P(C[k]), P(ends[k])
            methyl = k == 0 and (ends is ax) == axial
            fig.line(x1, y1, x2, y2, INK if methyl else col, 2.6 if methyl else 1.5, None if methyl else dash)
            dy = (12 if y2 > y1 else -3) if ends is ax else 5
            if methyl:
                fig.text(x2 + (4 if ends is ax else (5 if x2 > x1 else -5)), y2 + dy, "CH_3", 15, weight="bold",
                         anchor="middle" if ends is ax else ("start" if x2 > x1 else "end"))
            elif ends is ax and k in (2, 4) and axial:
                fig.text(x2, y2 + dy, "H", 15, RED, weight="bold")
            elif ends is ax:
                fig.text(x2, y2 + dy, "H", 13, col)
    for k in range(6):                                    # ring, front bonds thicker
        (x1, y1), (x2, y2) = P(C[k]), P(C[(k + 1) % 6])
        depth = (view(C[k], az)[2] + view(C[(k + 1) % 6], az)[2]) / 2
        fig.line(x1, y1, x2, y2, INK, 4 if depth < -0.35 else 2)
    return P(C[0])


draw(150, 140, 1, True)
draw(520, 140, -1, False)
fig.equilibrium(290, 90, 342)
fig.text(316, 74, "ring flip", 13, italic=True)
fig.text(165, 262, "axial methyl, about 5%", 15, weight="bold")
fig.text(495, 262, "equatorial methyl, about 95%", 15, weight="bold")
fig.text(165, 282, "crowded by the two axial H on the same side", 13)
fig.text(495, 282, "lower in free energy by 7.1 kJ/mol", 13)
fig.line(130, 310, 160, 310, RED, 1.5)
fig.text(166, 315, "axial bond", 13, RED, "start")
fig.line(320, 310, 350, 310, BLUE, 1.5, "4 3")
fig.text(356, 315, "equatorial bond (unmarked ends: H)", 13, BLUE, "start")
fig.save(__file__)
