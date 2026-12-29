"""Left: lengthwise section of a pine ovule with the ploidy of each part, schematic. Right: a conifer
torus-margo pit open and sealed, schematic.
Used by botany/plant-reproduction-and-diversity/gymnosperms."""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, PAPER, INK, RED, BLUE, GREEN, OCHRE


def oval(cx, cy, a, b):
    return [(cx + a * cos(2 * pi * k / 48), cy + b * sin(2 * pi * k / 48)) for k in range(48)]


fig = Svg(660, 420, font=13)
fig.text(160, 24, "Pine ovule before fertilisation", 14, weight="bold")
cx = 105
fig.path(oval(cx, 235, 85, 150), INK, 2, fill="#d9b98c", close=True)
fig.path(oval(cx, 250, 62, 122), INK, 1.5, fill="#f7ecd3", close=True)
fig.rect(cx - 13, 80, 26, 56, fill=PAPER, stroke="none")
fig.line(cx - 13, 87, cx - 13, 132)
fig.line(cx + 13, 87, cx + 13, 132)
fig.path(oval(cx, 280, 44, 82), INK, 1.5, fill="#cfe3c8", close=True)
for x in (cx - 18, cx + 18):
    fig.path(oval(x, 235, 11, 20), INK, 1.5, fill="#ffffff", close=True)
    fig.circle(x, 238, 5, fill=INK)
fig.circle(cx, 121, 8, fill=OCHRE)
fig.path([(cx, 129), (cx + 3, 150), (cx + 10, 172), (cx + 15, 190)], OCHRE, 4)
for y, x, a, b in ((100, cx + 10, "micropyle", None), (121, cx + 9, "pollen grain and", "tube (n)"),
                   (180, 157, "nucellus (2n)", None), (238, cx + 25, "egg (n) in an", "archegonium"),
                   (300, 147, "female gameto-", "phyte (n), food"), (355, 164, "integument (2n),", "future seed coat")):
    fig.line(x, y, 206, y, width=1)
    fig.text(210, y + 4, a, anchor="start")
    if b:
        fig.text(210, y + 20, b, anchor="start")


def pit(c, y, closed):
    for s in (-1, 1):
        fig.rect(c - 5, y + (45 if s > 0 else -72), 10, 27, fill="#b98d5a")
        for t in (-1, 1):
            fig.path([(c + 5 * t, y + 45 * s), (c + 20 * t, y + 36 * s), (c + 26 * t, y + 12 * s)], "#8a5f2e", 6)
    tx = c + (17 if closed else 0)
    for s in (-1, 1):
        fig.line(c, y + 45 * s, tx, y + 19 * s, BLUE, 1.8, "3 3")
    fig.line(tx, y - 19, tx, y + 19, INK, 7)


fig.line(335, 40, 335, 395, "#999999", 1)
fig.text(500, 24, "Pit between two tracheids", 14, weight="bold")
pit(500, 125, False)
pit(500, 310, True)
fig.text(500, 217, "open: water passes through the margo")
fig.text(500, 402, "sealed: torus pressed on the aperture")
fig.text(405, 160, "water", color=BLUE)
fig.text(595, 160, "water", color=BLUE)
fig.arrow(385, 125, 455, 125, BLUE)
fig.arrow(545, 125, 615, 125, BLUE)
fig.text(405, 314, "gas", color=RED)
fig.text(592, 306, "water under", color=BLUE)
fig.text(592, 322, "tension", color=BLUE)
fig.text(365, 72, "margo (net)", anchor="start")
fig.line(438, 72, 497, 88, width=1)
fig.text(565, 72, "torus (plug)", anchor="start")
fig.line(563, 74, 505, 112, width=1)
fig.save(__file__)
for p in (4.0e6, 1.5e6):
    print("sealing gap nm", 4 * 0.0728 / p * 1e9)
print("0.5 um pore holds MPa", 4 * 0.0728 / 0.5e-6 / 1e6, "freeze ratio", 4 ** (2 / 3))
