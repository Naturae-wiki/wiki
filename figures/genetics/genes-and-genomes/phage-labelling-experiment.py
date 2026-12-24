"""The logic of the 1952 phage experiment: labelled protein or labelled DNA, infection, blender, centrifuge.
Schematic, not to scale. Used by content/genetics/genes-and-genomes/dna-as-the-genetic-material.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 440, font=13)
GREY = "#8b857d"


def phage(x, y, coat, dna, full=True, s=1.0):
    """Phage with its tail down; coat and dna are (colour, width) of the shell and of the DNA inside."""
    head = [(0, -34), (12, -26), (12, -12), (0, -4), (-12, -12), (-12, -26)]
    fig.path([(x + s * a, y + s * b) for a, b in head], coat[0], coat[1], close=True, fill="#ffffff")
    fig.line(x, y - 4 * s, x, y + 12 * s, *coat)
    for d in (-9, 9):
        fig.line(x, y + 12 * s, x + d * s, y + 18 * s, *coat)
    if full:
        squiggle(x, y - 19 * s, dna, 7 * s)


def squiggle(x, y, dna, w=9):
    pts = [(-1, -0.7), (1, -0.7), (1, 0), (-1, 0), (-1, 0.7), (1, 0.7)]
    fig.path([(x + w * a, y + w * b) for a, b in pts], *dna)


for i, h in enumerate(("Labelled phage", "Infection", "Blender", "Centrifuge")):
    fig.text((75, 235, 395, 545)[i], 24, h, size=14, weight="bold")

for row, (y, name, coat, dna) in enumerate((
        (120, "^{35}S: protein labelled", (RED, 3.6), (GREY, 1.3)),
        (320, "^{32}P: DNA labelled", (GREY, 1.3), (BLUE, 3.6)))):
    phage(75, y, coat, dna, s=1.3)
    fig.text(75, y + 52, name, color=(RED, BLUE)[row])
    fig.arrow(125, y, 160, y)
    fig.rect(180, y + 6, 110, 44, rx=20)
    phage(235, y - 12, coat, dna, full=False)
    squiggle(235, y + 28, dna)
    fig.arrow(305, y, 335, y)
    fig.rect(345, y + 6, 100, 44, rx=20)
    squiggle(395, y + 28, dna)
    phage(395, y - 28, coat, dna, full=False)
    fig.arrow(458, y, 488, y)
    # tube: supernatant with empty coats, pellet with cells
    fig.path([(505, y - 62), (505, y + 38), (518, y + 56), (562, y + 56), (575, y + 38), (575, y - 62)])
    fig.line(505, y + 22, 575, y + 22, width=1, dash="4 3")
    for dx, dy in ((-17, -26), (16, -8)):
        phage(540 + dx, y + dy, coat, dna, full=False, s=0.8)
    for dx in (-15, 15):
        fig.rect(540 + dx - 13, y + 30, 26, 17, rx=8, width=1.2)
        squiggle(540 + dx, y + 38.5, (dna[0], min(dna[1], 2.4)), 5)
    c = (RED, BLUE)[row]
    fig.text(584, y - 28, "supernatant", anchor="start")
    fig.text(584, y + 35, "pellet", anchor="start")
    fig.text(584, y + (-11, 52)[row], "most label", color=c, anchor="start", weight="bold")
fig.line(20, 202, 640, 202, color=GREY, width=0.8)
fig.text(330, 412, "Thick coloured line: radioactive part. Thin grey line: unlabelled part.")
fig.text(330, 431, "The cells of the pellet go on to make new phage.")
fig.save(__file__)
