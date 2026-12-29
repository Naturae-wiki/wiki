"""Schematic domains of the four tiers of segmentation genes along the fly embryo, from broad gradients
to 7 and then 14 stripes. The positions of the 14 parasegments are computed on an even grid (30-86 % of length).
Used by developmental-biology/patterning-and-differentiation/drosophila-segmentation.
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 400, font=13)
X0, W = 170, 460
START, WIDTH = 0.30, 0.04          # first parasegment and parasegment width, fractions of embryo length
px = lambda x: X0 + W * x


def band(a, b, y, h, color, name=None, fill="none"):
    fig.rect(px(a), y, W * (b - a), h, fill=fill, stroke=color, width=1.6)
    if name:
        fig.text(px((a + b) / 2), y + h / 2 + 5, name, color=color)


def tier(y, name, sub):
    fig.text(12, y, name, anchor="start", weight="bold")
    fig.text(12, y + 17, sub, anchor="start")


fig.text(px(0), 20, "anterior", anchor="start")
fig.text(px(1), 20, "posterior", anchor="end")
fig.arrow(px(0.16), 16, px(0.8), 16)

tier(52, "Maternal", "proteins, graded")
y = 80
fig.path([(px(0), y)] + [(px(i / 60), y - 46 * exp(-i / 60 / 0.2)) for i in range(61)], BLUE, 2)
fig.path([(px(1 - i / 60), y - 46 * exp(-i / 60 / 0.2)) for i in range(61)] + [(px(1), y)], RED, 2, "6 3")
fig.text(px(0.2), 52, "Bicoid", color=BLUE, anchor="start")
fig.text(px(0.8), 52, "Nanos", color=RED, anchor="end")

tier(120, "Gap", "broad domains")
band(0, 0.47, 102, 20, BLUE, "Hunchback")
band(0.85, 0.96, 102, 20, BLUE, "Hb")
band(0.42, 0.58, 126, 20, GREEN, "Krüppel")
band(0.15, 0.35, 126, 20, OCHRE, "Giant")
band(0.69, 0.85, 126, 20, OCHRE, "Giant")
band(0.575, 0.73, 102, 20, RED, "Knirps")

tier(186, "Pair-rule", "7 stripes each")
for i in range(7):
    a = START + 2 * i * WIDTH
    fig.rect(px(a), 172, W * WIDTH, 24, fill=BLUE, stroke=BLUE)
    fig.rect(px(a + WIDTH), 200, W * WIDTH, 24, fill="none", stroke=RED)
fig.text(px(START) - 8, 189, "even-skipped", color=BLUE, anchor="end", italic=True)
fig.text(px(START) - 8, 217, "fushi tarazu", color=RED, anchor="end", italic=True)

tier(266, "Segment polarity", "14 stripes each")
for i in range(14):
    a = START + i * WIDTH
    fig.rect(px(a), 252, W * WIDTH / 4, 24, fill=INK, stroke=INK, width=1)
    fig.rect(px(a - WIDTH / 4), 280, W * WIDTH / 4, 24, fill="none", stroke=GREEN, width=1.4)
fig.text(px(START) - 12, 269, "engrailed", anchor="end", italic=True)
fig.text(px(START) - 12, 297, "wingless", color=GREEN, anchor="end", italic=True)

tier(338, "Parasegments", "units laid down")
for i in range(14):
    a = START + i * WIDTH
    fig.rect(px(a), 324, W * WIDTH, 24)
    fig.text(px(a + WIDTH / 2), 341, str(i + 1), size=13)
fig.text(px(0.5), 382, "Schematic: domain positions are approximate; early stripes overlap in the embryo.")
fig.save(__file__)
