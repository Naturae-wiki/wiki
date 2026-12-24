"""Glycolysis (downward) beside gluconeogenesis (upward): shared reversible steps and the three bypasses.

Used by content/biochemistry/metabolism/gluconeogenesis.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 520, font=13)
XC, XL, XR = 330, 290, 370
LEVELS = [("glucose", 70), ("glucose 6-phosphate", 150), ("fructose 6-phosphate", 220),
          ("fructose 1,6-bisphosphate", 300), ("phosphoenolpyruvate", 380), ("pyruvate", 490)]
fig.text(150, 26, "glycolysis, downward", 14, BLUE, weight="bold")
fig.text(510, 26, "gluconeogenesis, upward", 14, RED, weight="bold")
for name, y in LEVELS:
    fig.rect(XC - 92, y - 15, 184, 30, stroke=INK, width=1.2, rx=6)
    fig.text(XC, y + 5, name, 13, weight="bold")
Y = dict(LEVELS)


def down(a, b, *label):
    fig.arrow(XL, Y[a] + 17, XL, Y[b] - 18, BLUE, 2.6)
    for i, s in enumerate(label):
        fig.text(XL - 12, (Y[a] + Y[b]) / 2 + 5 + 16 * (i - (len(label) - 1) / 2), s, 13, BLUE, anchor="end")


def up(a, b, *label):
    fig.arrow(XR, Y[a] - 17, XR, Y[b] + 18, RED, 2.6)
    for i, s in enumerate(label):
        fig.text(XR + 12, (Y[a] + Y[b]) / 2 + 5 + 16 * (i - (len(label) - 1) / 2), s, 13, RED, anchor="start")


down("glucose", "glucose 6-phosphate", "hexokinase", "uses ATP")
up("glucose 6-phosphate", "glucose", "glucose 6-phosphatase", "releases phosphate")
down("fructose 6-phosphate", "fructose 1,6-bisphosphate", "phosphofructokinase-1", "uses ATP")
up("fructose 1,6-bisphosphate", "fructose 6-phosphate", "fructose 1,6-bisphosphatase", "releases phosphate")
for a, b, s in (("glucose 6-phosphate", "fructose 6-phosphate", "1 shared step"),
                ("fructose 1,6-bisphosphate", "phosphoenolpyruvate", "6 shared steps")):
    fig.arrow(XC, Y[a] + 17, XC, Y[b] - 17, INK, 1.6, both=True)
    fig.text(XC + 12, (Y[a] + Y[b]) / 2 + 5, s, 13, anchor="start")
down("phosphoenolpyruvate", "pyruvate", "pyruvate kinase", "makes ATP")
fig.arrow(390, 473, 440, 451, RED, 2.6)
fig.rect(400, 420, 110, 28, stroke=RED, width=1.2, rx=6)
fig.text(455, 439, "oxaloacetate", 13, weight="bold")
fig.arrow(440, 418, 390, 398, RED, 2.6)
fig.text(436, 474, "pyruvate carboxylase, uses ATP", 13, RED, anchor="start")
fig.text(436, 404, "PEP carboxykinase, uses GTP", 13, RED, anchor="start")
fig.save(__file__)
