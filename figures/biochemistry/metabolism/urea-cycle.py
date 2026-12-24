"""The urea cycle, split between the mitochondrial matrix and the cytosol, with the two entries of
nitrogen (free ammonium and aspartate) marked.

Used by content/biochemistry/metabolism/nitrogen-metabolism.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 430)
fig.rect(12, 12, 636, 158, stroke=OCHRE, width=1.6, rx=14)
fig.text(26, 34, "mitochondrial matrix", 14, OCHRE, "start", "bold")
fig.text(26, 194, "cytosol", 14, OCHRE, "start", "bold")


def node(x, y, s):
    fig.text(x, y, s, 15, BLUE, weight="bold")


node(330, 62, "carbamoyl phosphate")
node(190, 142, "ornithine")
node(470, 142, "citrulline")
node(500, 270, "argininosuccinate")
node(330, 380, "arginine")
fig.text(96, 57, "NH_4^+ + HCO_3^−", 14, RED, weight="bold")
fig.arrow(160, 57, 240, 57, INK, 2)
fig.text(200, 45, "1", 14, INK, weight="bold")
fig.text(200, 77, "2 ATP", 13, GREEN)
fig.arrow(235, 137, 422, 137, INK, 2)
fig.text(320, 158, "2", 14, INK, weight="bold")
fig.path([(330, 72), (332, 100), (350, 130)], INK, 2)
fig.arrow(345, 122, 352, 135, INK, 2)
fig.arrow(474, 152, 492, 250, INK, 2)
fig.text(472, 215, "3", 14, INK, "end", "bold")
fig.arrow(580, 208, 496, 224, RED, 1.8)
fig.text(586, 204, "aspartate", 14, RED, "start", "bold")
fig.text(586, 224, "ATP", 13, GREEN, "start")
fig.arrow(470, 284, 370, 362, INK, 2)
fig.text(405, 318, "4", 14, INK, "end", "bold")
fig.arrow(434, 314, 500, 338, INK, 1.8)
fig.text(506, 344, "fumarate", 14, INK, "start")
fig.arrow(295, 362, 196, 154, INK, 2)
fig.text(262, 262, "5", 14, INK, "start", "bold")
fig.arrow(232, 230, 160, 262, RED, 1.8)
fig.text(154, 268, "urea", 15, RED, "end", "bold")
fig.arrow(330, 300, 278, 318, INK, 1.8)
fig.text(334, 300, "H_2O", 13, INK, "start")
fig.text(330, 416, "nitrogen enters twice (ammonium, aspartate) and leaves as urea", 13)
fig.save(__file__)
