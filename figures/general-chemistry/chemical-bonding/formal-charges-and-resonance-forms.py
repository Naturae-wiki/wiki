"""Formal charges of three octet structures of the cyanate ion, and the two resonance forms of the ethanoate ion.

Formal charges are computed from the bonds and the lone electrons of each drawing.
Used by content/general-chemistry/chemical-bonding/formal-charge-and-resonance.md
"""
import sys
from math import cos, radians, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import BLUE, GREEN, INK, RED, Svg

VALENCE = {"H": 1, "C": 4, "N": 5, "O": 6}
fig = Svg(660, 400)


def dots(pos, groups, r=14):
    for angle in groups:
        a = radians(angle)
        cx, cy = pos[0] + r * cos(a), pos[1] - r * sin(a)
        for s in (-1, 1):
            fig.circle(cx - s * 4 * sin(a), cy - s * 4 * cos(a), 2.1, fill=BLUE, stroke="none", width=0)


def signed(q):
    return "0" if q == 0 else f"{'+' if q > 0 else '−'}{abs(q)}"


fig.text(330, 24, "Cyanate ion, OCN^−: three structures that obey the octet rule", weight="bold")
FORMS = [("A", 3, 1, [180], [90, 0, -90]), ("B", 2, 2, [135, 225], [45, -45]), ("C", 1, 3, [90, 180, -90], [0])]
NOTES = ["best: small charges, − on O", "second: small charges, − on N", "poor: a charge of −2, + on O"]
for k, (name, nc, co, n_dots, o_dots) in enumerate(FORMS):
    x = 112 + 218 * k
    pos = fig.molecule([("N", -1, 0), ("C", 0, 0), ("O", 1, 0)], [(0, 1, nc), (1, 2, co)], x=x, y=78, scale=56, size=18)
    dots(pos[0], n_dots)
    dots(pos[2], o_dots)
    charges = [VALENCE["N"] - 2 * len(n_dots) - nc, VALENCE["C"] - nc - co, VALENCE["O"] - 2 * len(o_dots) - co]
    assert sum(charges) == -1 and 2 * (len(n_dots) + len(o_dots) + nc + co) == 16
    fig.text(x - 96, 60, name, 15, weight="bold")
    for (px, _), q in zip(pos, charges):
        fig.text(px, 124, signed(q), 16, RED if q else INK, weight="bold")
    fig.text(x, 150, NOTES[k], 13, GREEN if k == 0 else INK)
fig.text(330, 174, "The numbers under the atoms are the formal charges; in each structure they add up to −1.", 13)
fig.line(20, 192, 640, 192, INK, 0.8)

fig.text(330, 218, "Ethanoate ion: two equivalent forms, one real structure", weight="bold")
ATOMS = [("<H_3C", -1, 0), ("C", 0, 0), ("O", 0.5, 0.87), ("O", 0.5, -0.87)]
left = fig.molecule(ATOMS, [(0, 1, 1), (1, 2, 2), (1, 3, 1)], x=120, y=296, scale=50, size=18)
dots(left[2], [105, 15])
dots(left[3], [30, -60, -150])
fig.text(left[3][0] + 23, left[3][1] + 22, "−", 18, RED, weight="bold")
right = fig.molecule(ATOMS, [(0, 1, 1), (1, 2, 1), (1, 3, 2)], x=334, y=296, scale=50, size=18)
dots(right[2], [150, 60, -30])
dots(right[3], [-105, -15])
fig.text(right[2][0] + 23, right[2][1] - 10, "−", 18, RED, weight="bold")
# lone pair of the lower O forms the new pi bond; the old pi bond becomes a lone pair of the upper O
fig.curved(left[3][0] + 16, left[3][1] - 11, left[3][0] + 22, left[3][1] - 36, left[1][0] + 21, left[1][1] + 17)
fig.curved(left[1][0] + 21, left[1][1] - 18, left[1][0] + 52, left[1][1] - 14, left[2][0] + 13, left[2][1] + 11)
fig.arrow(202, 296, 246, 296, both=True)
fig.arrow(418, 296, 452, 296, dash="4 4")
hybrid = fig.molecule(ATOMS, [(0, 1, 1), (1, 2, 1), (1, 3, 1)], x=544, y=296, scale=50, size=18)
for j in (2, 3):
    (x1, y1), (x2, y2) = hybrid[1], hybrid[j]
    s = 1 if j == 2 else -1
    ux, uy = (x2 - x1) / 50, (y2 - y1) / 50
    ox, oy = -6 * uy * s, 6 * ux * s
    fig.line(x1 + 12 * ux + ox, y1 + 12 * uy + oy, x2 - 12 * ux + ox, y2 - 12 * uy + oy, INK, 1.6, "4 4")
    fig.text(x2 + 13, y2 + 6, "−½", 16, RED, "start", weight="bold")
fig.text(120, 386, "form 1", 13)
fig.text(334, 386, "form 2", 13)
fig.text(544, 386, "hybrid: both bonds of order 1½", 13)
fig.save(__file__)
