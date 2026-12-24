"""The nine constitutional isomers of C3H6O, grouped by family, with the two keto-enol pairs marked.
The list was obtained by enumerating every connected graph with these valences.
Used by organic-chemistry/structure-of-organic-molecules/structural-isomerism."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

ZIG = [(-1.32, -0.09), (-0.4, 0.3), (0.4, -0.3), (1.32, 0.09)]


def chain(labels, kinds):
    return [(l, *q) for l, q in zip(labels, ZIG)], [(i, i + 1, k) for i, k in enumerate(kinds)]


T = [(-0.87, -0.5), (0, 0), (0, 1), (0.87, -0.5)]
propanone = [("", *T[0]), ("", *T[1]), ("O", *T[2]), ("", *T[3])], [(0, 1, 1), (1, 2, 2), (1, 3, 1)]
propenol2 = [("", *T[0]), ("", *T[1]), ("OH", *T[2]), ("", *T[3])], [(0, 1, 2), (1, 2, 1), (1, 3, 1)]
propanal = chain(["", "", "", "O"], [1, 1, 2])
propenol1 = chain(["", "", "", "OH"], [1, 2, 1])
allyl = chain(["", "", "", "OH"], [2, 1, 1])
vinyl = chain(["", "", "O", ""], [2, 1, 1])
oxetane = [("", 0.5, 0.5), ("", -0.5, 0.5), ("O", -0.5, -0.5), ("", 0.5, -0.5)], [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1)]
oxirane = [("", 1.18, 0), ("", 0.18, 0), ("", -0.68, 0.5), ("O", -0.68, -0.5)], [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 1, 1)]
cyclopropanol = [("OH", 1.18, 0), ("", 0.18, 0), ("", -0.68, 0.5), ("", -0.68, -0.5)], [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 1, 1)]

fig = Svg(660, 442)
fig.text(330, 22, "One formula, nine connectivities: C_3H_6O", 16, weight="bold")
col, row = [130, 330, 530], [84, 212, 340]


def put(c, r, mol, name, family, color):
    fig.molecule(*mol, col[c], row[r], scale=36)
    fig.text(col[c], row[r] + 46, name, 14)
    fig.text(col[c], row[r] + 63, family, 13, color, italic=True)


put(0, 0, propanone, "propanone", "ketone", RED)
put(0, 1, propenol2, "prop-1-en-2-ol", "enol", BLUE)
put(1, 0, propanal, "propanal", "aldehyde", RED)
put(1, 1, propenol1, "prop-1-en-1-ol", "enol", BLUE)
put(2, 0, allyl, "prop-2-en-1-ol", "alkene and alcohol", BLUE)
put(2, 1, vinyl, "methoxyethene", "alkene and ether", GREEN)
put(0, 2, oxetane, "oxetane", "cyclic ether", GREEN)
put(1, 2, oxirane, "methyloxirane", "cyclic ether (epoxide)", GREEN)
put(2, 2, cyclopropanol, "cyclopropanol", "cyclic alcohol", BLUE)
for c in (0, 1):   # tautomeric pairs, vertical two-headed arrow beside the structures
    x = col[c] - 84
    fig.arrow(x, 88, x, 210, OCHRE, both=True)
    fig.raw(f'<text transform="translate({x - 7},149) rotate(-90)" font-size="13" fill="{OCHRE}" '
            f'text-anchor="middle">tautomers</text>')
fig.text(330, 432, "Each has one degree of unsaturation: one C=C, one C=O or one ring.", 13, italic=True)
fig.save(__file__)
