"""Section of a shelled amniotic egg with the four extraembryonic membranes (schematic, not to scale).

Used by content/zoology/animal-diversity/reptiles.md
"""
import sys
from math import cos, pi, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 330, font=14)


def oval(cx, cy, a, b, color, width, fill="none", dash=None, n=60):
    pts = [(cx + a * cos(2 * pi * i / n), cy + b * sin(2 * pi * i / n)) for i in range(n)]
    fig.path(pts, color, width, dash, fill, True)


oval(330, 165, 178, 138, INK, 5, "#F6EBD6")          # shell, albumen inside
oval(330, 160, 152, 114, BLUE, 2.4, "#ffffff")       # chorion
oval(298, 212, 80, 46, OCHRE, 2.4, "#F2D08A")        # yolk sac
oval(418, 158, 42, 62, GREEN, 2.4, "#E3EBDA", "7 4")   # allantois
oval(284, 112, 66, 42, RED, 2.4, "#DCE8F0")          # amnion
# embryo: curved body with a head and an eye
fig.path([(262, 108), (274, 121), (292, 127), (310, 122), (320, 110)], INK, 11)
fig.circle(258, 102, 11, fill=INK)
fig.circle(254, 99, 2, fill="#ffffff", stroke="none")
fig.line(296, 128, 300, 168, INK, 4)                  # stalk to the yolk sac
fig.line(316, 120, 377, 146, INK, 4)                  # stalk to the allantois
fig.text(296, 220, "yolk", 14)


def label(x, y, anchor, name, role, tx, ty):
    fig.text(x, y, name, 14, weight="bold", anchor=anchor)
    fig.text(x, y + 17, role, 13, anchor=anchor)
    fig.line(x + (6 if anchor == "end" else -6), y - 2, tx, ty, INK, 1.1)


label(136, 60, "end", "Amnion", "fluid around embryo", 224, 95)
label(136, 140, "end", "Embryo", "inside the amnion", 246, 104)
label(136, 232, "end", "Yolk sac", "takes up yolk", 220, 214)
label(520, 60, "start", "Chorion", "lines the inside", 448, 88)
label(520, 128, "start", "Allantois", "waste; blood for", 458, 150)
fig.text(520, 162, "gas exchange", 13, anchor="start")
label(520, 214, "start", "Shell", "with pores", 502, 198)
label(520, 278, "start", "Albumen", "water, protein", 430, 262)
fig.save(__file__)
