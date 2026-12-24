"""Top: the three stereoisomers of tartaric acid (2,3-dihydroxybutanedioic acid) and their relationships.
Bottom: E and Z forms of 2-chlorobut-2-ene with the higher-priority group on each carbon marked.
Used by organic-chemistry/structure-of-organic-molecules/diastereomers-and-geometric-isomers."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

fig = Svg(660, 480)
S = 50
BONDS = [(0, 1, "hash"), (0, 2, 1), (2, 3, "hash"), (0, 4, "wedge"), (0, 5, "wedge"), (2, 6, "wedge"), (2, 7, "wedge")]


def tartaric(x, y, upper_right, lower_right):
    """Vertical chain bent away from the reader; OH on the right if the flag is true, else on the left."""
    def pair(right, h):
        return [("<HO" if not right else "H", -0.9, h), ("OH" if right else "H", 0.9, h)]
    atoms = [("", 0, 0.5), ("CO_2H", 0, 1.4), ("", 0, -0.5), ("CO_2H", 0, -1.4)] + pair(upper_right, 0.5) + pair(lower_right, -0.5)
    return fig.molecule(atoms, BONDS, x, y, scale=S)


fig.text(330, 20, "Tartaric acid: three stereoisomers", weight="bold")
XS = (100, 320, 550)
Y0 = 122
tartaric(XS[0], Y0, True, False)
tartaric(XS[1], Y0, False, True)
tartaric(XS[2], Y0, True, True)
fig.line(XS[2] - 72, Y0, XS[2] + 52, Y0, GREEN, 1.6, "6 4")
fig.text(XS[2] + 57, Y0 - 1, "mirror", 13, GREEN, "start")
fig.text(XS[2] + 57, Y0 + 12, "plane", 13, GREEN, "start")
fig.arrow(172, Y0, 250, Y0, RED, both=True)
fig.text(211, Y0 - 10, "enantiomers", 13, RED)
fig.arrow(388, Y0, 462, Y0, BLUE, both=True, dash="5 3")
fig.text(426, Y0 - 10, "diastereomers", 13, BLUE)
for x, name, mp, sol in zip(XS, ("(2R,3R)", "(2S,3S)", "(2R,3S), meso"), ("169–172 °C", "169–172 °C", "165–166 °C"), ("1.33", "1.33", "1.25")):
    fig.text(x, 226, name, 15, weight="bold")
    fig.text(x, 246, "melts at " + mp, 13)
    fig.text(x, 264, f"solubility {sol} kg/L", 13)

fig.line(20, 284, 640, 284, "#b9b0a4", 1)
fig.text(330, 306, "2-Chlorobut-2-ene: compare the higher-priority groups", weight="bold")


def alkene(x, y, z_form):
    top, bottom = (("CH_3", RED), ("H", INK)) if z_form else (("H", INK), ("CH_3", RED))
    atoms = [("", -0.5, 0), ("", 0.5, 0), ("Cl", -1, 0.87), ("<H_3C", -1, -0.87), (top[0], 1, 0.87), (bottom[0], 1, -0.87)]
    p = fig.molecule(atoms, [(0, 1, 2), (0, 2, 1), (0, 3, 1), (1, 4, 1), (1, 5, 1)], x, y, scale=48,
                     colors={2: RED, 4: top[1], 5: bottom[1]})
    fig.circle(p[2][0], p[2][1], 15, stroke=RED)
    q = p[4] if z_form else p[5]
    fig.circle(q[0] + 9, q[1] + 1, 19, stroke=RED)


alkene(190, 370, True)
alkene(470, 370, False)
fig.text(190, 450, "Z: marked groups on the same side", 14)
fig.text(470, 450, "E: marked groups on opposite sides", 14)
fig.text(330, 472, "Cl ranks above CH_3 on the left carbon, CH_3 above H on the right carbon.", 13, italic=True)
fig.save(__file__)
