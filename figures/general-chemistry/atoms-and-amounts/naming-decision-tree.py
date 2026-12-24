"""Decision tree that leads from the formula of a simple inorganic compound to its systematic name.

Used by content/general-chemistry/atoms-and-amounts/chemical-formulas-and-nomenclature.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 380, font=13)


def question(x, y, w, lines):
    fig.rect(x - w / 2, y, w, 18 * len(lines) + 10, fill="#efe8da", rx=12)
    for i, s in enumerate(lines):
        fig.text(x, y + 19 + 18 * i, s, 13)


def result(x, y, w, head, rule, examples, col):
    fig.rect(x - w / 2, y, w, 134, stroke=col, width=2)
    fig.text(x, y + 20, head, 13, col, weight="bold")
    for i, s in enumerate(rule):
        fig.text(x, y + 41 + 17 * i, s, 13)
    for i, s in enumerate(examples):
        fig.text(x, y + (82 if len(rule) < 3 else 102) + 20 * i, s, 13, col)


def branch(x1, y1, x2, y2, s, sx, sy, anchor):
    fig.arrow(x1, y1, x2, y2)
    fig.text(sx, sy, s, 13, anchor=anchor, weight="bold")


question(330, 12, 270, ["Is the compound made of ions?"])
question(168, 100, 216, ["Can the metal form cations", "of more than one charge?"])
question(492, 100, 216, ["Is it an acid dissolved", "in water?"])
branch(250, 42, 185, 98, "yes", 205, 66, "end")
branch(410, 42, 475, 98, "no", 455, 66, "start")
for x1, x2, s, sx, an in ((130, 82, "no", 92, "end"), (206, 246, "yes", 236, "start"),
                          (454, 414, "no", 424, "end"), (530, 578, "yes", 566, "start")):
    branch(x1, 148, x2, 230, s, sx, 188, an)
result(82, 234, 156, "Fixed charge", ["cation + anion"], ["MgCl_2", "magnesium", "chloride"], BLUE)
result(246, 234, 156, "Variable charge", ["cation(charge)", "+ anion"], ["FeCl_3", "iron(III) chloride"], GREEN)
result(414, 234, 164, "Molecular", ["prefixes count", "the atoms"], ["N_2O_5", "dinitrogen pentoxide"], RED)
result(578, 234, 148, "Acid", ["-ide: hydro…ic", "-ate: …ic", "-ite: …ous"], ["HNO_3, nitric acid"], OCHRE)
fig.save(__file__)
