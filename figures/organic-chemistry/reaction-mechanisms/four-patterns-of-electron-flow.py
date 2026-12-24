"""Four elementary steps with curved arrows: substitution on bromomethane, addition of hydroxide to ethanal,
protonation of 2-methylpropene, ionisation of 2-chloro-2-methylpropane.
Used by organic-chemistry/reaction-mechanisms/nucleophiles-electrophiles-and-curved-arrows."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 540)
S = 42


def dots(x, y):
    for s in (-3.2, 3.2):
        fig.circle(x, y + s, 1.7, BLUE, BLUE, 0.5)


def label(n, y, head, *lines):
    fig.text(14, y - 14, f"{n}. {head}", 14, anchor="start", weight="bold")
    for i, s in enumerate(lines):
        fig.text(14, y + 6 + 17 * i, s, 13, anchor="start")


def hydroxide(x, y):
    fig.molecule([("<HO", 0, 0)], [], x, y)
    fig.text(x + 10, y - 9, "−", 14, weight="bold")
    dots(x + 14, y)


def cation(x, y):
    """tert-butyl cation, flat, with the charge beside the central carbon."""
    fig.molecule([("", 0, 0), ("", 0, 1), ("", -0.87, -0.5), ("", 0.87, -0.5)], [(0, 1, 1), (0, 2, 1), (0, 3, 1)], x, y, scale=38)
    fig.text(x + 13, y + 3, "+", 17, RED, weight="bold")


def ion(x, y, s):
    fig.text(x - 32, y + 6, "+", 18)
    fig.text(x, y + 6, s, 16)


# 1. substitution
y = 66
label(1, y, "Lone pair, σ bond", "breaks as the new", "bond forms")
hydroxide(208, y)
p = fig.molecule([("<H_3C", 0, 0), ("Br", 1.1, 0)], [(0, 1, 1)], 318, y, scale=S)
fig.curved(230, y - 6, 262, y - 50, p[0][0] - 2, y - 12)
fig.curved((p[0][0] + p[1][0]) / 2, y - 4, (p[0][0] + p[1][0]) / 2 + 14, y - 42, p[1][0] + 1, y - 12)
fig.arrow(376, y, 426, y)
fig.molecule([("<HO", 0, 0), ("CH_3", 1.1, 0)], [(0, 1, 1)], 494, y, scale=S)
ion(608, y, "Br^−")

# 2. addition to a carbonyl group
y = 196
label(2, y, "Lone pair, π bond", "a pair retreats on", "to oxygen")
hydroxide(208, y)
p = fig.molecule([("", 0, 0), ("O", 0, 1), ("<H_3C", -0.75, -0.75), ("H", 0.75, -0.75)], [(0, 1, 2), (0, 2, 1), (0, 3, 1)],
                 318, y - 5, scale=S)
cx, cy = p[0]
fig.curved(230, y - 6, 268, y - 44, cx - 4, cy - 4)
fig.curved(cx + 6, cy - 18, cx + 36, cy - 26, p[1][0] + 10, p[1][1] - 2)
fig.arrow(376, y, 426, y)
fig.molecule([("", 0, 0), ("O^−", 0, 1), ("<HO", -1, 0), ("CH_3", 0.75, -0.75), ("<H", -0.45, -0.85)],
             [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)], 520, y - 3, scale=S)

# 3. protonation of an alkene
y = 326
label(3, y, "π bond, proton", "the pair of the", "double bond attacks")
p = fig.molecule([("", 0, 0), ("CH_2", 1.1, 0), ("", -0.5, 0.87), ("", -0.5, -0.87)], [(0, 1, 2), (0, 2, 1), (0, 3, 1)],
                 226, y, scale=S)
q = fig.molecule([("H", 0, 0), ("Br", 1.1, 0)], [(0, 1, 1)], 333, y, scale=S)
fig.curved(p[0][0] + 20, y - 6, p[1][0] + 16, y - 62, q[0][0] - 3, y - 12)
fig.curved((q[0][0] + q[1][0]) / 2, y - 4, (q[0][0] + q[1][0]) / 2 + 14, y - 42, q[1][0] + 1, y - 12)
fig.arrow(384, y, 434, y)
cation(505, y - 9)
ion(608, y, "Br^−")

# 4. ionisation
y = 456
label(4, y, "σ bond alone", "the leaving group", "takes the pair")
p = fig.molecule([("", 0, 0), ("Cl", 1.1, 0), ("", -1, 0), ("", 0, 1), ("", 0, -1)], [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)],
                 285, y, scale=S)
fig.curved((p[0][0] + p[1][0]) / 2, y - 4, (p[0][0] + p[1][0]) / 2 + 14, y - 42, p[1][0] + 1, y - 12)
fig.arrow(384, y, 434, y)
cation(505, y - 9)
ion(608, y, "Cl^−")

for y in (130, 260, 390):
    fig.line(14, y, 646, y, "#d0c7ba", 1)
fig.text(330, 527, "Each arrow starts at an electron pair and ends where the pair goes.", 13, italic=True)
fig.save(__file__)
