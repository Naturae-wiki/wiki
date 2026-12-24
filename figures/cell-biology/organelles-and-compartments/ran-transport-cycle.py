"""Import and export cycles across the nuclear envelope, driven by the RanGTP gradient.

Used by content/cell-biology/organelles-and-compartments/nucleus-and-nuclear-pores.md
Run: python3 figures/cell-biology/organelles-and-compartments/ran-transport-cycle.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 440, font=13)
PORES = [100, 260, 420, 570]
TOP, BOT = 205, 231          # outer and inner nuclear membrane
fig.text(12, 22, "CYTOPLASM: RanGTP scarce", anchor="start", weight="bold")
fig.text(12, 428, "NUCLEUS: RanGTP abundant", anchor="start", weight="bold")
fig.text(180, 50, "Import cycle", color=BLUE, weight="bold", size=14)
fig.text(495, 50, "Export cycle", color=RED, weight="bold", size=14)

# envelope: two membranes joined at the rim of each pore
edges = [0] + [e for p in PORES for e in (p - 24, p + 24)] + [660]
for a, b in zip(edges[::2], edges[1::2]):
    fig.rect(a if a else -10, TOP, (b - a) + (10 if a == 0 or b == 660 else 0), BOT - TOP,
             fill="#e8dfcc", width=2, rx=12)
fig.text(180, 222, "envelope")
fig.text(340, 222, "envelope")


def box(x, y, lines, color, w):
    h = 17 * len(lines) + 9
    fig.rect(x - w / 2, y - h / 2, w, h, fill="#ffffff", stroke=color, rx=6)
    for i, s in enumerate(lines):
        fig.text(x, y - h / 2 + 18 + 17 * i, s)


# import: down with cargo, back up with RanGTP
box(100, 125, ["importin", "+ NLS cargo"], BLUE, 104)
box(260, 125, ["importin", "+ RanGTP"], BLUE, 104)
box(100, 310, ["importin", "+ NLS cargo"], BLUE, 104)
box(260, 310, ["importin", "+ RanGTP"], BLUE, 104)
fig.arrow(100, 150, 100, 284, BLUE, 2.2)
fig.arrow(260, 284, 260, 150, BLUE, 2.2)
fig.arrow(154, 310, 206, 310, BLUE, 2.2)
fig.arrow(206, 125, 154, 125, BLUE, 2.2)
fig.text(180, 352, "RanGTP binds, cargo is released")
fig.text(180, 92, "RanGAP: GTP hydrolysed, Ran leaves")

# export: up with cargo and RanGTP, back down empty
box(420, 125, ["exportin + NES", "cargo + RanGTP"], RED, 122)
box(420, 310, ["exportin + NES", "cargo + RanGTP"], RED, 122)
box(585, 125, ["exportin", "alone"], RED, 90)
box(585, 310, ["exportin", "alone"], RED, 90)
fig.arrow(420, 284, 420, 150, RED, 2.2)
fig.arrow(570, 150, 570, 284, RED, 2.2)
fig.arrow(483, 125, 538, 125, RED, 2.2)
fig.arrow(538, 310, 483, 310, RED, 2.2)
fig.text(500, 352, "cargo and RanGTP bind together")
fig.text(500, 92, "RanGAP: GTP hydrolysed, all released")

# what keeps RanGTP high in the nucleus
fig.rect(140, 370, 380, 32, fill="#eef2e6", stroke=GREEN, rx=6)
fig.text(330, 391, "RCC1 on chromatin: RanGDP + GTP → RanGTP + GDP")
fig.save(__file__)
