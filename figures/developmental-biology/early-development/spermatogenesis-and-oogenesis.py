"""Spermatogenesis and oogenesis in a mammal side by side: cells, chromosome sets and DNA content.
Used by developmental-biology/early-development/gametogenesis.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

fig = Svg(660, 470, font=13)
fig.text(155, 24, "Spermatogenesis", size=15, weight="bold", color=BLUE)
fig.text(505, 24, "Oogenesis", size=15, weight="bold", color=RED)
Y = [62, 160, 262, 364]
for y, a, b in zip(Y, ("mitosis", "4C, 2n", "2C, n", "1C, n"), ("2n", "after S phase", "after meiosis I", "after meiosis II")):
    fig.text(330, y - 1, a, weight="bold")
    fig.text(330, y + 16, b)
# male
def cell(x, y, r, c, fill="#ffffff"):
    fig.circle(x, y, r, fill=fill, stroke=c, width=1.8)
    fig.circle(x, y, min(6, r * 0.45), fill=c, stroke=c)
cell(155, Y[0], 15, BLUE)
fig.text(177, Y[0] + 5, "spermatogonium", anchor="start")
fig.curved(138, 54, 96, 62, 138, 71, color=BLUE)
fig.text(103, 66, "renews", anchor="end")
fig.arrow(155, 80, 155, 138)
cell(155, Y[1], 19, BLUE)
fig.text(130, Y[1] - 1, "primary", anchor="end")
fig.text(130, Y[1] + 15, "spermatocyte", anchor="end")
for x in (95, 215):
    fig.arrow(155 + (x - 155) * 0.25, 183, x, Y[2] - 19)
    cell(x, Y[2], 15, BLUE)
    for d in (-30, 30):
        fig.arrow(x + d * 0.35, Y[2] + 18, x + d, Y[3] - 14)
        cell(x + d, Y[3], 10, BLUE)
fig.text(155, Y[2] - 4, "secondary", size=13)
fig.text(155, Y[2] + 12, "(two)", size=13)
fig.text(155, Y[3] + 30, "four spermatids")
fig.arrow(155, Y[3] + 38, 155, Y[3] + 62)
fig.text(155, Y[3] + 80, "four sperm")
# female
cell(505, Y[0], 15, RED)
fig.text(527, Y[0] + 5, "oogonium", anchor="start")
fig.arrow(505, 80, 505, 128)
cell(505, Y[1], 29, RED)
fig.text(541, Y[1] - 1, "primary oocyte", anchor="start")
fig.text(541, Y[1] + 15, "ARREST 1", anchor="start", weight="bold", color=OCHRE)
fig.arrow(505, 192, 505, 230)
cell(505, Y[2], 29, RED)
fig.text(541, Y[2] - 1, "secondary oocyte", anchor="start", size=13)
fig.text(541, Y[2] + 15, "ARREST 2", anchor="start", weight="bold", color=OCHRE)
fig.arrow(484, 185, 440, Y[2] - 9)
cell(434, Y[2], 7, RED)
fig.text(434, Y[2] + 25, "polar body")
fig.arrow(505, 294, 505, 332)
cell(505, Y[3], 29, RED)
fig.text(541, Y[3] + 5, "egg", anchor="start")
fig.arrow(484, 287, 440, Y[3] - 9)
cell(434, Y[3], 7, RED)
fig.text(434, Y[3] + 25, "polar body")
fig.text(505, Y[3] + 58, "one large cell;")
fig.text(505, Y[3] + 76, "meiosis II ends after sperm entry")
fig.save(__file__)
