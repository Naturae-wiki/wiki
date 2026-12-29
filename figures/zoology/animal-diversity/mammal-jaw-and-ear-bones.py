"""Jaw joint and ear bones: the basic plan of reptiles and birds compared with a living mammal (schematic).

Used by content/zoology/animal-diversity/mammals.md
"""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

fig = Svg(660, 300, font=14)
Q, A, ST, D = "#C4D4E0", "#E9C27E", "#ffffff", "#E4DCCB"


def oval(cx, cy, a, b, fill):
    fig.path([(cx + a * cos(2 * pi * i / 36), cy + b * sin(2 * pi * i / 36)) for i in range(36)], INK, 1.8, None, fill, True)


def teeth(x0, n, y, step, h):
    for i in range(n):
        x = x0 + i * step
        fig.path([(x, y), (x + step * 0.38, y - h), (x + step * 0.76, y)], INK, 1.3, None, "#ffffff", True)


for ox in (0, 330):
    fig.rect(ox + 8, 8, 314, 284, stroke="#b9b0a4", width=1, rx=6)
fig.text(165, 32, "Reptiles and birds: basic plan", 15, weight="bold")
fig.text(495, 32, "Mammals", 15, weight="bold")

# left: joint between quadrate (upper) and articular (lower), one ear bone
fig.path([(30, 190), (205, 178), (212, 214), (30, 216)], INK, 1.8, None, D, True)
teeth(36, 9, 188, 17, 12)
oval(236, 196, 26, 16, A)
oval(238, 158, 17, 22, Q)
fig.line(256, 150, 286, 136, INK, 5)
fig.text(120, 206, "dentary", 14)
fig.text(236, 201, "A", 14, weight="bold")
fig.text(238, 163, "Q", 14, weight="bold")
fig.text(296, 133, "S", 14, weight="bold")
fig.circle(237, 180, 5, fill=RED, stroke=RED)
fig.line(232, 183, 176, 142, RED, 1.2)
fig.text(120, 138, "jaw joint: Q on A", 14, RED)
fig.text(165, 252, "one ear bone: S", 14)
fig.text(165, 274, "lower jaw of several bones", 14)

# right: dentary reaches the skull, A and Q form the ear chain
o = 330
fig.path([(o + 30, 190), (o + 160, 182), (o + 184, 128), (o + 204, 128), (o + 206, 200), (o + 180, 218), (o + 30, 214)],
         INK, 1.8, None, D, True)
teeth(o + 34, 3, 189, 9, 10)
teeth(o + 63, 1, 188, 15, 22)
teeth(o + 82, 5, 187, 15, 11)
fig.rect(o + 168, 100, 60, 22, fill="#ffffff", width=1.8)
fig.text(o + 118, 206, "dentary", 14)
fig.circle(o + 194, 125, 5, fill=RED, stroke=RED)
fig.line(o + 188, 125, o + 156, 138, RED, 1.2)
fig.text(o + 84, 136, "jaw joint: dentary", 14, RED)
fig.text(o + 84, 153, "on squamosal", 14, RED)
fig.text(o + 198, 90, "squamosal", 13)
oval(o + 232, 150, 12, 9, A)
oval(o + 256, 146, 10, 10, Q)
fig.line(o + 268, 144, o + 284, 140, INK, 5)
fig.text(o + 232, 176, "A", 14, weight="bold")
fig.text(o + 256, 173, "Q", 14, weight="bold")
fig.text(o + 294, 144, "S", 14, weight="bold")
fig.text(o + 165, 252, "three ear bones: A, Q and S", 14)
fig.text(o + 165, 274, "lower jaw of one bone, the dentary", 14)
fig.save(__file__)
