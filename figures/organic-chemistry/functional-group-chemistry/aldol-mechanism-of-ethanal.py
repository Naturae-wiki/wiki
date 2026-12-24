"""Base-catalysed aldol addition of ethanal with curved arrows, and dehydration to but-2-enal.
Used by organic-chemistry/functional-group-chemistry/aldol-reaction."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 400)
S = 42


def dots(x, y):
    for s in (-3.2, 3.2):
        fig.circle(x + s, y, 1.7, BLUE, BLUE, 0.5)


def chain(x, y, o, kind, alpha=None):
    """H3C-C(beta)(O)-CH2-CHO with vertices for the carbons."""
    return fig.molecule([("<H_3C", 0, 0), ("", 0.87, 0.5), (o, 0.87, 1.5), ("", 1.74, 0), ("", 2.61, 0.5),
                         ("O", 2.61, 1.5), ("H", 3.48, 0)],
                        [(0, 1, 1), (1, 2, 1), (1, 3, kind), (3, 4, 1), (4, 5, 2), (4, 6, 1)], x, y, scale=S)


y = 100
fig.text(14, 24, "Enolate + ethanal", 14, anchor="start", weight="bold")
fig.text(440, 24, "Alkoxide", 14, anchor="start", weight="bold")
b = fig.molecule([("", 0, 0), ("O^−", 0, 1.05), ("<H", -0.87, -0.5), ("CH_2", 0.95, -0.5)],
                 [(0, 1, 1), (0, 2, 1), (0, 3, 2)], 75, y, scale=S)
dots(b[1][0], b[1][1] - 13)
fig.curved(b[1][0] - 7, b[1][1] - 16, b[1][0] - 38, b[1][1] + 8, b[0][0] - 5, (b[0][1] + b[1][1]) / 2)
e = fig.molecule([("", 0, 0), ("O", 0, 1.05), ("CH_3", 0.87, -0.5), ("<H", -0.87, -0.5)],
                 [(0, 1, 2), (0, 2, 1), (0, 3, 1)], 245, y, scale=S)
mx, my = (b[0][0] + b[3][0]) / 2, (b[0][1] + b[3][1]) / 2
fig.curved(mx + 5, my - 7, mx + 60, my - 62, e[0][0] - 6, e[0][1] - 4)
cy = (e[0][1] + e[1][1]) / 2
fig.curved(e[0][0] + 6, cy, e[0][0] + 36, cy - 8, e[1][0] + 10, e[1][1] - 2)
fig.equilibrium(330, y, 390)
chain(500, y, "O^−", 1)
fig.text(360, 184, "new C–C bond: α carbon of one molecule, carbonyl carbon of the other", 13, italic=True)
fig.line(14, 204, 646, 204, "#d0c7ba", 1)
y = 290
fig.text(14, 228, "Protonated: 3-hydroxybutanal", 14, anchor="start", weight="bold")
p = chain(130, y, "OH", 1)
fig.text(p[1][0] - 2, p[1][1] + 20, "β", 14, BLUE)
fig.text(p[3][0], p[3][1] + 20, "α", 14, BLUE)
fig.arrow(260, y, 360, y)
fig.text(310, y - 12, "− H_2O", 14)
fig.text(310, y + 22, "heat", 13)
fig.text(420, 228, "But-2-enal (E)", 14, anchor="start", weight="bold")
q = fig.molecule([("<H_3C", 0, 0), ("", 0.87, 0.5), ("", 1.74, 0), ("", 2.61, 0.5), ("O", 2.61, 1.5), ("H", 3.48, 0)],
                 [(0, 1, 1), (1, 2, 2), (2, 3, 1), (3, 4, 2), (3, 5, 1)], 500, y, scale=S)
fig.text(q[1][0] - 2, q[1][1] - 10, "β", 14, BLUE)
fig.text(q[2][0], q[2][1] + 20, "α", 14, BLUE)
fig.text(330, 380, "C=C and C=O are conjugated in the product; this helps to drive the loss of water.", 13, italic=True)
fig.save(__file__)
