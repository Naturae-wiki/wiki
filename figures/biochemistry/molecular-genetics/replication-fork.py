"""A replication fork: polarity of the templates, leading strand and Okazaki fragments (schematic).

Used by content/biochemistry/molecular-genetics/dna-replication.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

fig = Svg(660, 330)
TOP, BOT, FORK = 85, 245, 470
# parental strands (black): separated on the left, paired on the right
fig.path([(50, TOP), (380, TOP), (FORK, 157), (620, 157)], width=3)
fig.path([(50, BOT), (380, BOT), (FORK, 173), (620, 173)], width=3)
for x in range(FORK + 10, 620, 14):
    fig.line(x, 159, x, 171, width=1)
fig.text(36, TOP + 5, "3′")
fig.text(634, 157, "5′")
fig.text(36, BOT + 5, "5′")
fig.text(634, 184, "3′")


def new_strand(x5, x3, y, color):
    """New strand with its RNA primer (thick, dashed) at the 5' end and the arrow at the 3' end."""
    s = 1 if x3 > x5 else -1
    fig.line(x5, y, x5 + s * 32, y, OCHRE, 6, "5 7")
    fig.arrow(x5 + s * 40, y, x3, y, color, 3)
    fig.text(x5 - s * 11, y + 5, "5′", size=13, color=color)
    fig.text(x3 + s * 9, y + 5, "3′", size=13, color=color)


for x in range(66, 362, 14):
    fig.line(x, TOP + 3, x, TOP + 15, width=1)
new_strand(66, 366, TOP + 20, BLUE)
for a, b in ((370, 238), (190, 74)):
    for x in range(b + 6, a, 14):
        fig.line(x, BOT - 15, x, BOT - 3, width=1)
    new_strand(a, b, BOT - 20, RED)
fig.text(215, TOP - 18, "Template of the leading strand", size=13)
fig.text(225, TOP + 46, "Leading strand: continuous", color=BLUE)
fig.text(225, BOT - 42, "Lagging strand: Okazaki fragments", color=RED)
fig.text(215, BOT + 24, "Template of the lagging strand", size=13)
fig.text(545, 138, "parental duplex", size=13)
fig.arrow(500, 212, 600, 212, INK, 2)
fig.text(550, 232, "fork movement", size=13)
fig.line(150, 305, 182, 305, OCHRE, 6, "5 7")
fig.text(194, 310, "RNA primer, later replaced by DNA", size=13, anchor="start")
fig.save(__file__)
