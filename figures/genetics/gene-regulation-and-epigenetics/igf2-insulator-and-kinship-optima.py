"""The H19/Igf2 insulator on the two parental chromosomes, and the kinship model of growth demand.

Left: schematic, not to scale. Right: marginal benefit exp(-x) of a growth factor to the offspring, and the
marginal cost weighted by the chance that a sib carries the same allele: c/2 for the maternal allele and
c p/2 for the paternal one, with c = 0.5 and p = 0.5; optima ln 4 = 1.39 and ln 8 = 2.08.
Used by genetics/gene-regulation-and-epigenetics/genomic-imprinting.
"""
import sys
from math import exp, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 370, font=13)
GREY = "#e7dfd0"


def gene(x, y, w, name, on):
    fig.rect(x, y - 13, w, 26, "#dfe8d3" if on else GREY, GREEN if on else INK, 2 if on else 1.2, 3)
    fig.text(x + w / 2, y + 5, name, italic=True)
    fig.text(x + w / 2, y + 31, "on" if on else "off", color=GREEN if on else INK, weight="bold" if on else None)


def chromosome(y, title, maternal):
    fig.text(20, y - 72, title, 14, weight="bold", anchor="start")
    fig.line(20, y, 335, y, INK, 2)
    gene(35, y, 58, "Igf2", not maternal)
    gene(205, y, 50, "H19", maternal)
    fig.rect(130, y - 9, 44, 18, "#fbf8f2", INK, 1.5)
    fig.text(152, y + 5, "ICR")
    fig.circle(306, y, 13, "#f0dfc0", OCHRE, 2)
    fig.text(306, y + 5, "E", weight="bold")


chromosome(110, "Maternal chromosome", True)
fig.rect(127, 70, 50, 23, "#d5e0e9", BLUE, 1.6, 9)
fig.text(152, 86, "CTCF", color=BLUE)
fig.curved(303, 95, 270, 58, 232, 94, OCHRE)
fig.text(152, 141, "bare", color=BLUE)
chromosome(255, "Paternal chromosome", False)
for x in (136, 147, 158, 169):
    fig.line(x, 246, x, 236, RED)
    fig.circle(x, 232, 4, RED, RED)
fig.curved(303, 240, 180, 172, 66, 239, OCHRE)
fig.text(152, 286, "methylated", color=RED)
fig.text(20, 325, "ICR: imprinting control region", anchor="start")
fig.text(20, 345, "E: enhancer, shared by the two genes", anchor="start")

C, Q = 0.5, 0.5
X = lambda x: 400 + x * 78
Y = lambda v: 310 - v * 235
fig.text(522, 22, "Growth demand (model)", 14, weight="bold")
fig.line(400, 310, 645, 310)
fig.line(400, 310, 400, 62)
fig.text(400, 50, "marginal benefit or cost", anchor="start")
for x in range(4):
    fig.line(X(x), 310, X(x), 315)
    fig.text(X(x), 331, str(x))
for v in (0, 0.5, 1):
    fig.line(395, Y(v), 400, Y(v))
    fig.text(391, Y(v) + 5, f"{v:g}", anchor="end")
fig.text(522, 354, "amount of growth factor, x")
fig.path([(X(k / 20), Y(exp(-k / 20))) for k in range(61)], INK, 2.4)
fig.text(X(0.62), Y(0.62), "benefit to the offspring", anchor="start")
for v, color, dash, name in ((C / 2, RED, "7 4", "maternal allele"), (C * Q / 2, BLUE, None, "paternal allele")):
    x = -log(v)
    fig.line(X(0), Y(v), X(3), Y(v), color, 1.8, dash)
    fig.line(X(x), Y(v), X(x), 310, color, 1.2, "2 3")
    fig.circle(X(x), Y(v), 5, color, color)
    print(name, round(x, 2))
fig.text(X(3), Y(C / 2) - 8, "cost, maternal", color=RED, anchor="end")
fig.text(X(0) + 6, Y(C * Q / 2) + 18, "cost, paternal", color=BLUE, anchor="start")
fig.save(__file__)
