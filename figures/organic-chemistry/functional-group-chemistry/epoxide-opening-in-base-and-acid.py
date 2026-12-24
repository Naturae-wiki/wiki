"""Ring opening of 2,2-dimethyloxirane by methoxide (attack on the CH2 carbon) and by methanol in acid (attack on the
more substituted carbon), with the two isomeric products.
Used by organic-chemistry/functional-group-chemistry/ethers-and-epoxides."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 470)
S = 50
# 0 substituted carbon, 1 CH2 carbon, 2 oxygen, 3 and 4 methyl carbons
RING = [(0, 1, 1), (0, 2, 1), (1, 2, 1), (0, 3, 1), (0, 4, 1)]


def epoxide(x, y, o):
    return fig.molecule([("", 0, 0), ("", 1, 0), (o, 0.5, 0.87), ("", -0.87, 0.4), ("", -0.75, -0.65)], RING, x, y, scale=S)


def pair(x, y, flat=False):
    for s in (-3.2, 3.2):
        fig.circle(x + (s if flat else 0), y + (0 if flat else s), 1.7, BLUE, BLUE, 0.5)


def product(x, y, left, right):
    """Chain C(CH3)2-CH2 with one group on each carbon."""
    fig.molecule([("", 0, 0), ("", 1, -0.4), (left, 0, 1), ("", -0.9, 0.35), ("", -0.6, -0.8), (right, 1.85, 0.15)],
                 [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1), (1, 5, 1)], x, y, scale=S - 8)


# base
fig.text(14, 24, "In base: the nucleophile takes the less crowded carbon", 14, anchor="start", weight="bold")
p = epoxide(110, 112, "O")
fig.text(p[1][0] + 4, p[1][1] - 9, "CH_2", 13, anchor="start")
nx, ny = 216, 176
fig.text(nx, ny, "^−OCH_3", 15)
pair(nx - 34, ny - 5)
fig.curved(nx - 39, ny - 5, p[1][0] + 12, ny - 6, p[1][0] + 2, p[1][1] + 6)
fig.curved((p[1][0] + p[2][0]) / 2 + 3, (p[1][1] + p[2][1]) / 2 - 1, p[2][0] + 42, p[2][1] + 4, p[2][0] + 10, p[2][1] - 3)
fig.arrow(276, 118, 372, 118)
fig.text(324, 106, "then H^+ from", 13)
fig.text(324, 138, "CH_3OH", 13)
product(475, 112, "OH", "OCH_3")
fig.text(490, 196, "1-methoxy-2-methylpropan-2-ol", 13)

fig.line(14, 224, 646, 224, "#d0c7ba", 1)

# acid
fig.text(14, 250, "In acid: the nucleophile takes the carbon that better bears positive charge", 14, anchor="start", weight="bold")
p = epoxide(110, 342, "OH")
fig.text(p[2][0] + 1, p[2][1] - 12, "+", 16, RED, weight="bold")
fig.text(p[1][0] + 4, p[1][1] - 9, "CH_2", 13, anchor="start")
fig.text(p[0][0] - 13, p[0][1] - 13, "δ+", 14, RED)
nx, ny = 196, 420
fig.text(nx, ny, "HOCH_3", 15)
pair(nx - 38, ny - 5)
fig.curved(nx - 43, ny - 5, p[0][0] + 12, ny - 8, p[0][0] + 2, p[0][1] + 6)
fig.curved((p[0][0] + p[2][0]) / 2 - 3, (p[0][1] + p[2][1]) / 2 - 1, p[2][0] - 40, p[2][1] + 2, p[2][0] - 10, p[2][1] - 3)
fig.arrow(276, 348, 372, 348)
fig.text(324, 336, "then H^+ to", 13)
fig.text(324, 368, "CH_3OH", 13)
product(475, 342, "OCH_3", "OH")
fig.text(490, 428, "2-methoxy-2-methylpropan-1-ol", 13)
fig.text(330, 460, "Plain line ends are CH_3 groups.", 13, italic=True)
fig.save(__file__)
