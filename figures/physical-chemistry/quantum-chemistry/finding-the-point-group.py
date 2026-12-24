"""Decision tree for the point group of a molecule: four questions, then the mirror planes, with one example each.
Used by content/physical-chemistry/quantum-chemistry/molecular-symmetry-in-chemistry.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 486, font=13)


def question(y, lines):
    fig.rect(12, y - 27, 178, 54, "none", BLUE, 1.8, rx=8)
    for i, s in enumerate(lines):
        fig.text(101, y - 5 + 18 * i if len(lines) == 2 else y + 5, s, 13, BLUE)


def exits(y, rows, label="yes"):
    """rows: (condition, group, example)"""
    h = 23
    y0 = y - h * (len(rows) - 1) / 2
    fig.arrow(190, y, 236, y)
    fig.text(212, y - 6, label, 13)
    if len(rows) > 1:
        fig.line(242, y0 - 9, 242, y0 + h * (len(rows) - 1) + 9, INK, 1.4)
    for i, (c, g, ex) in enumerate(rows):
        yy = y0 + h * i + 5
        fig.text(252, yy, c, 13, anchor="start")
        fig.text(440, yy, g, 15, RED, "start", weight="bold")
        fig.text(494, yy, ex, 13, anchor="start")


fig.text(252, 20, "then look for", 13, anchor="start", italic=True)
fig.text(440, 20, "group", 13, anchor="start", italic=True)
fig.text(494, 20, "example", 13, anchor="start", italic=True)
YS = (54, 142, 234, 326)
question(YS[0], ["Is it linear?"])
exits(YS[0], [("a centre of inversion", "D_{∞h}", "carbon dioxide"), ("no centre", "C_{∞v}", "hydrogen chloride")])
question(YS[1], ["Several axes", "of order 3 or more?"])
exits(YS[1], [("four C_3, six σ, no i", "T_d", "methane"), ("three C_4, with i", "O_h", "SF_6"), ("six C_5, with i", "I_h", "C_{60}")])
question(YS[2], ["Is there an axis C_n,", "n = 2 or more?"])
exits(YS[2], [("a mirror plane", "C_s", "HOCl"), ("only a centre", "C_i", "meso-tartaric acid"), ("nothing", "C_1", "CHFClBr")], "no")
question(YS[3], ["n axes C_2 at right", "angles to C_n?"])
exits(YS[3], [("plane σ_h", "D_{nh}", "benzene, n = 6"), ("planes σ_d only", "D_{nd}", "allene, n = 2"), ("no plane", "D_n", "[Co(en)_3]^{3+}, n = 3")])
for a, b, s in ((0, 1, "no"), (1, 2, "no"), (2, 3, "yes")):
    fig.arrow(101, YS[a] + 27, 101, YS[b] - 27)
    fig.text(110, (YS[a] + YS[b]) / 2 + 5, s, 13, anchor="start")
fig.line(101, YS[3] + 27, 101, 428)
fig.text(110, 384, "no", 13, anchor="start")
fig.arrow(101, 428, 236, 428)
fig.line(242, 384, 242, 472, INK, 1.4)
for i, (c, g, ex) in enumerate([("plane σ_h", "C_{nh}", "trans-C_2H_2Cl_2, n = 2"), ("n planes σ_v", "C_{nv}", "ammonia, n = 3"),
                                ("only an axis S_{2n}", "S_{2n}", "rare"), ("nothing else", "C_n", "H_2O_2, n = 2")]):
    yy = 399 + 23 * i
    fig.text(252, yy, c, 13, anchor="start")
    fig.text(440, yy, g, 15, RED, "start", weight="bold")
    fig.text(494, yy, ex, 13, anchor="start")
fig.save(__file__)
