"""Proton transfer from water to ammonia with curved arrows, and the two conjugate pairs.
Used by content/general-chemistry/equilibrium-acids-and-bases/bronsted-lowry-acids-and-bases.md"""
import sys
from math import atan2, cos, hypot, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

fig = Svg(660, 330)
S = 19


def atom(x, y, s, color=INK):
    fig.text(x, y + 0.36 * S, s, S, color, weight="bold" if color != INK else None)


def bond(a, b):
    d = hypot(b[0] - a[0], b[1] - a[1])
    ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
    fig.line(a[0] + 12 * ux, a[1] + 12 * uy, b[0] - 11 * ux, b[1] - 11 * uy, width=1.8)


def pair(c, angle, r=15):
    """Two dots for a lone pair on the atom at c, in the direction angle (radians, y down)."""
    x, y = c[0] + r * cos(angle), c[1] + r * sin(angle)
    for s in (-3.5, 3.5):
        fig.circle(x - s * sin(angle), y + s * cos(angle), 1.7, fill=INK, stroke="none")


Y0 = 165
# ammonia: three bonds and one lone pair
N = (85, Y0)
for h in ((68, Y0 - 38), (45, Y0 + 8), (78, Y0 + 41)):
    bond(N, h)
    atom(*h, "H")
atom(*N, "N")
pair(N, 0)
fig.text(135, Y0 + 45, "+", 18)
# water: two bonds and two lone pairs; the proton to be transferred in red
O, Hp, H2 = (243, Y0), (199, Y0), (258, Y0 + 41)
bond(O, Hp)
bond(O, H2)
atom(*Hp, "H", RED)
atom(*H2, "H")
atom(*O, "O")
pair(O, -1.45)
pair(O, -0.1)
fig.curved(106, Y0 - 5, 150, Y0 - 52, 193, Y0 - 11)
fig.curved(221, Y0 + 5, 219, Y0 + 40, 237, Y0 + 13)
fig.equilibrium(300, Y0, 355)
# ammonium: four bonds, no lone pair
N2 = (430, Y0)
for h, c in (((413, Y0 - 38), INK), ((390, Y0 + 8), INK), ((423, Y0 + 41), INK), ((474, Y0), RED)):
    bond(N2, h)
    atom(*h, "H", c)
atom(*N2, "N")
fig.text(446, Y0 - 9, "+", 16)
fig.text(506, Y0 + 45, "+", 18)
# hydroxide: one bond, three lone pairs
O2, H3 = (565, Y0), (580, Y0 + 41)
bond(O2, H3)
atom(*H3, "H")
atom(*O2, "O")
for a in (3.14, -1.45, -0.1):
    pair(O2, a)
fig.text(584, Y0 - 11, "−", 17)
# names and conjugate pairs
for x, s in ((85, "base"), (430, "conjugate acid")):
    fig.text(x, 80, s, 15, BLUE)
fig.path([(85, 60), (85, 42), (430, 42), (430, 60)], BLUE, 1.6)
fig.text(257, 32, "conjugate pair NH_4^+ / NH_3", 15, BLUE)
for x, s in ((243, "acid"), (565, "conjugate base")):
    fig.text(x, 252, s, 15, OCHRE)
fig.path([(243, 262), (243, 282), (565, 282), (565, 262)], OCHRE, 1.6, "7 5")
fig.text(404, 304, "conjugate pair H_2O / OH^−", 15, OCHRE)
fig.save(__file__)
