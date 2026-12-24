"""Three pairs of elementary steps at a metal centre, with the change of oxidation state and electron count.
Used by inorganic-chemistry/transition-metals-and-organometallics/organometallic-reactions."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

fig = Svg(660, 440)


def bond(a, b, kind=1, color=INK, dash=None):
    """Bond between two label centres, trimmed at both ends; kind 2 is a double bond."""
    d = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
    ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
    for o in ((0,) if kind == 1 else (-2.5, 2.5)):
        fig.line(a[0] + 11 * ux - o * uy, a[1] + 11 * uy + o * ux,
                 b[0] - 11 * ux - o * uy, b[1] - 11 * uy + o * ux, color, dash=dash)


def atom(p, s, color=INK, anchor="middle"):
    fig.text(p[0] + {"middle": 0, "start": -6, "end": 6}[anchor], p[1] + 5, s, 16, color, anchor)


def row(y, title, forward, back, ox, el):
    fig.text(16, y - 58, title, 15, anchor="start", weight="bold")
    fig.equilibrium(232, y, 306)
    fig.text(269, y - 14, forward, 13)
    fig.text(269, y + 24, back, 13)
    fig.text(478, y - 8, ox, 13, anchor="start")
    fig.text(478, y + 14, el, 13, anchor="start")


# 1. oxidative addition
y = 85
row(y, "Two new ligands from one molecule", "addition", "elimination", "oxidation state +2 (→)", "electron count +2 (→)")
atom((60, y), "L_nM", anchor="end")
fig.text(92, y + 5, "+", 16)
atom((130, y), "X", RED); atom((172, y), "Y", BLUE); bond((130, y), (172, y))
m = (370, y); atom(m, "L_nM", anchor="end")
for q, s, c in (((410, y - 28), "X", RED), ((410, y + 28), "Y", BLUE)):
    atom(q, s, c); bond(m, q)
fig.line(16, 150, 644, 150, "#b9b0a0", 1)

# 2. migratory insertion
y = 225
row(y, "A ligand moves onto its neighbour", "insertion", "deinsertion", "oxidation state unchanged", "electron count −2 (→)")
m = (60, y); atom(m, "L_nM", anchor="end")
c1, r = (104, y + 24), (104, y - 26)
atom(c1, "C"); atom((150, y + 24), "O"); bond(m, c1); bond(c1, (150, y + 24), 2)
atom(r, "R", RED); bond(m, r)
fig.curved(112, y - 18, 134, y - 4, 111, y + 12, RED)
m = (370, y); atom(m, "L_nM", anchor="end")
c1 = (414, y); atom(c1, "C"); bond(m, c1)
atom((440, y - 34), "O"); bond(c1, (440, y - 34), 2)
atom((440, y + 34), "R", RED); bond(c1, (440, y + 34))
fig.rect(336, y + 24, 14, 14, stroke=GREEN)
fig.text(343, y + 56, "vacant site", 13, GREEN)
fig.line(16, 292, 644, 292, "#b9b0a0", 1)

# 3. beta-hydride elimination
y = 367
row(y, "A hydrogen moves from carbon to the metal", "elimination", "insertion", "oxidation state unchanged", "electron count +2 (→)")
m = (60, y + 22); atom(m, "L_nM", anchor="end")
a, b, h = (108, y + 22), (108, y - 24), (62, y - 24)
atom(a, "CH_2", anchor="start"); atom(b, "CHR", anchor="start"); atom(h, "H", RED)
bond(m, a); bond(a, b); bond(b, h)
fig.line(61, y - 13, 61, y + 10, RED, 1.6, "4 4")
fig.text(146, y + 27, "α", 14, BLUE); fig.text(150, y - 19, "β", 14, BLUE)
m = (370, y); atom(m, "L_nM", anchor="end")
atom((370, y - 34), "H", RED); bond(m, (370, y - 34))
a, b = (424, y + 22), (424, y - 22)
atom(a, "CH_2", anchor="start"); atom(b, "CHR", anchor="start"); bond(a, b, 2)
fig.line(383, y, 418, y)
fig.save(__file__)
