"""The same two carboxylations separated in space (C4 leaf) or in time (CAM leaf).

Left: a mesophyll cell and a bundle-sheath cell working side by side by day.
Right: one mesophyll cell at night and by day.
Used by: content/botany/plant-physiology/c4-and-cam-photosynthesis.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 400, font=13)
NIGHT, DAY, SHEATH = "#dfe5ea", "#f7efd9", "#dfe8d2"


def cell(x, w, title, fill):
    fig.rect(x, 76, w, 270, fill=fill, rx=10)
    fig.text(x + w / 2, 336, title, weight="bold")


# C4: two cells, one time
fig.text(160, 24, "C4: separated in space", 15, weight="bold")
cell(12, 140, "mesophyll cell", DAY)
cell(168, 140, "bundle sheath", SHEATH)
fig.text(62, 50, "CO_2 from the air")
fig.arrow(62, 57, 62, 126, BLUE)
fig.text(82, 143, "PEP carboxylase", color=BLUE)
fig.arrow(62, 151, 62, 178, BLUE)
fig.text(62, 196, "C_4 acid", weight="bold")
fig.arrow(92, 191, 206, 191, INK, 2)
fig.text(238, 196, "C_4 acid", weight="bold")
fig.arrow(238, 204, 238, 230, RED)
fig.text(238, 248, "CO_2, concentrated", color=RED)
fig.arrow(238, 255, 238, 275, GREEN)
fig.text(238, 291, "rubisco and", color=GREEN)
fig.text(238, 307, "Calvin cycle", color=GREEN)
fig.path([(226, 204), (206, 218), (192, 218)], OCHRE)
fig.arrow(192, 218, 72, 218, OCHRE)
fig.text(62, 236, "C_3 acid", color=OCHRE)
fig.path([(34, 226), (24, 226), (24, 162)], OCHRE)
fig.arrow(24, 162, 24, 151, OCHRE)
fig.text(82, 268, "PEP remade,", color=OCHRE)
fig.text(82, 285, "costs 2 ATP", color=OCHRE)
fig.text(160, 370, "both steps by day, stomata open")

# CAM: one cell, two times
fig.line(330, 40, 330, 385, width=1, dash="3 4")
fig.text(500, 24, "CAM: separated in time", 15, weight="bold")
cell(352, 140, "night", NIGHT)
cell(508, 140, "day, same cell", DAY)
fig.text(402, 50, "CO_2 from the air")
fig.arrow(402, 57, 402, 126, BLUE)
fig.text(422, 143, "PEP carboxylase", color=BLUE)
fig.arrow(402, 151, 402, 184, BLUE)
for x in (402, 578):
    fig.circle(x, 209, 25, fill="#ffffff")
    fig.text(x, 206, "malic", weight="bold")
    fig.text(x, 220, "acid", weight="bold")
fig.arrow(427, 209, 553, 209, INK, 2)
fig.arrow(578, 234, 578, 254, RED)
fig.text(578, 269, "CO_2, concentrated", color=RED)
fig.arrow(578, 275, 578, 287, GREEN)
fig.text(578, 300, "rubisco and", color=GREEN)
fig.text(578, 315, "Calvin cycle", color=GREEN)
fig.text(402, 254, "vacuole fills")
fig.text(422, 285, "PEP comes from", color=OCHRE)
fig.text(422, 301, "stored starch or sugar", 13, color=OCHRE)
fig.text(578, 127, "vacuole empties")
fig.text(422, 370, "stomata open")
fig.text(578, 370, "stomata mostly shut")
fig.save(__file__)
