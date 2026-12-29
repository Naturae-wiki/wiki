"""One parcel of air followed through the lung and air sacs of a bird during two breaths (simplified).

Used by content/zoology/animal-diversity/birds.md
"""
import sys
from math import pi, sqrt, cos, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 392, font=14)
SHADE = "#BFD3E0"
STEPS = [("1. First breath in", "to the rear sacs", "rear", True),
         ("1. First breath out", "through the lung", "lung", False),
         ("2. Second breath in", "to the front sacs", "front", True),
         ("2. Second breath out", "out of the body", "out", False)]


def oval(cx, cy, a, b, fill):
    fig.path([(cx + a * cos(2 * pi * i / 40), cy + b * sin(2 * pi * i / 40)) for i in range(40)], INK, 1.8, None, fill, True)


for k, (title, sub, where, inn) in enumerate(STEPS):
    ox, oy = 12 + 326 * (k % 2), 8 + 192 * (k // 2)
    fig.rect(ox, oy, 310, 178, stroke="#b9b0a4", width=1, rx=6)
    fig.text(ox + 12, oy + 22, title, 15, anchor="start", weight="bold")
    fig.text(ox + 298, oy + 22, sub, 14, anchor="end")
    grow = 1.0 if inn else 0.78                # sacs swell on inhalation, shrink on exhalation
    y = oy + 118
    oval(ox + 98, y, 38 * grow, 34 * grow, SHADE if where == "front" else "#ffffff")
    oval(ox + 258, y, 42 * grow, 38 * grow, SHADE if where == "rear" else "#ffffff")
    fig.rect(ox + 146, y - 20, 62, 40, fill=SHADE if where == "lung" else "#ffffff", width=1.8)
    for i in range(1, 4):
        fig.line(ox + 150, y - 20 + 10 * i, ox + 204, y - 20 + 10 * i, "#9a9187", 1)
    fig.text(ox + 98, y + 5, "front", 13)
    fig.text(ox + 258, y + 5, "rear", 13)
    fig.text(ox + 177, y + 38, "lung", 13)
    if where == "rear":
        fig.path([(ox + 14, oy + 58), (ox + 258, oy + 58)], BLUE, 3)
        fig.arrow(ox + 258, oy + 58, ox + 258, y - 40, BLUE, 3)
        fig.text(ox + 20, oy + 50, "fresh air in", 13, BLUE, anchor="start")
    elif where == "lung":
        fig.arrow(ox + 224, y, ox + 194, y, BLUE, 3)
    elif where == "front":
        fig.arrow(ox + 160, y, ox + 122, y, BLUE, 3)
    else:
        fig.path([(ox + 98, y - 28), (ox + 98, oy + 58)], RED, 3, "7 4")
        fig.arrow(ox + 98, oy + 58, ox + 14, oy + 58, RED, 3, "7 4")
        fig.text(ox + 110, oy + 62, "used air out", 13, RED, anchor="start")
fig.save(__file__)
