"""The two transesterifications of pre-mRNA splicing, with the lariat intermediate.

Schematic, not to scale. Used by content/genetics/genes-and-genomes/rna-splicing.md
"""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 440, 14)
E1, E2 = "#9fb8c9", "#e3c48f"


def exon(x, y, w, fill, label):
    fig.rect(x, y - 14, w, 28, fill)
    fig.text(x + w / 2, y + 5, label)


def lariat(x, y, r):
    """Loop closed at the branch point (x, y), as a 60-point circle standing on the line."""
    fig.path([(x + r * sin(2 * pi * k / 60), y - r + r * cos(2 * pi * k / 60)) for k in range(61)], BLUE, 2.5)
    fig.circle(x, y, 4, RED, RED)


# precursor
y = 100
fig.text(14, 24, "Precursor", weight="bold", anchor="start")
fig.line(150, y, 440, y, BLUE, 2.5)
exon(40, y, 110, E1, "exon 1")
exon(440, y, 110, E2, "exon 2")
fig.circle(330, y, 4, RED, RED)
fig.text(165, y - 10, "GU")
fig.text(330, y - 12, "A", weight="bold")
fig.text(382, y - 10, "UCUUCC")
fig.text(425, y - 10, "AG")
fig.curved(328, y - 30, 240, y - 90, 151, y - 19)
fig.text(255, y - 74, "step 1: 2′-OH of A attacks", color=RED, anchor="start")
fig.text(150, y + 36, "5′ splice site")
fig.text(330, y + 24, "branch point")
fig.text(440, y + 36, "3′ splice site")

# intermediate
y = 260
fig.text(14, 176, "Intermediates", weight="bold", anchor="start")
exon(40, y, 110, E1, "exon 1")
fig.text(155, y + 5, "3′-OH", color=RED, anchor="start")
fig.line(330, y, 440, y, BLUE, 2.5)
lariat(330, y, 34)
fig.text(425, y - 10, "AG")
exon(440, y, 110, E2, "exon 2")
fig.text(372, y - 48, "lariat: G joined to A by a 2′–5′ bond", anchor="start")
fig.curved(178, y + 12, 310, y + 70, 438, y + 17)
fig.text(330, y + 64, "step 2: 3′-OH of exon 1 attacks", color=RED)

# products
y = 400
fig.text(14, 352, "Products", weight="bold", anchor="start")
exon(40, y, 110, E1, "exon 1")
exon(150, y, 110, E2, "exon 2")
fig.text(150, y + 32, "joined exons")
fig.line(420, y, 530, y, BLUE, 2.5)
lariat(420, y, 27)
fig.text(538, y + 5, "AG–OH", anchor="start")
fig.text(480, y + 32, "excised intron")
fig.save(__file__)
