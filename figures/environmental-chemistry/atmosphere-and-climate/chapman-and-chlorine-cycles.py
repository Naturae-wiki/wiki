"""Left: the four Chapman reactions between O2, O and O3. Right: the ClO/O catalytic cycle of chlorine.

Used by content/environmental-chemistry/atmosphere-and-climate/stratospheric-ozone.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

fig = Svg(660, 300)


def box(x, y, s, w=64):
    fig.rect(x - w / 2, y - 20, w, 40, rx=8)
    fig.text(x, y + 6, s, 17, weight="bold")


# left: Chapman cycle
fig.text(165, 22, "Chapman reactions", 15, weight="bold")
box(45, 150, "O_2")
box(160, 150, "O", 50)
box(295, 150, "O_3")
fig.arrow(79, 150, 133, 150, BLUE, 2)
fig.text(106, 138, "1: light", 13, BLUE)
fig.arrow(187, 140, 261, 140, GREEN, 2)
fig.text(224, 128, "2: + O_2, M", 13, GREEN)
fig.arrow(261, 160, 187, 160, BLUE, 2)
fig.text(224, 182, "3: light", 13, BLUE)
fig.path([(160, 172), (160, 235), (295, 235), (295, 172)], RED, 2, "7 4")
fig.path([(227, 235), (227, 258), (45, 258)], RED, 2, "7 4")
fig.arrow(45, 258, 45, 173, RED, 2)
fig.text(136, 277, "4: O + O_3 gives 2 O_2 (slow)", 13, RED)
fig.text(228, 70, "steps 2 and 3: fast exchange", 13)
fig.line(228, 78, 228, 110, INK, 1, "3 3")

# right: chlorine cycle
fig.line(345, 35, 345, 285, "#cfc8bb", 1)
fig.text(505, 22, "Catalysis by chlorine", 15, weight="bold")
box(435, 150, "Cl", 56)
box(575, 150, "ClO", 60)
fig.curved(440, 128, 505, 65, 568, 128, INK, 2)
fig.curved(568, 172, 505, 235, 440, 172, INK, 2)
fig.text(505, 62, "O_3 in, O_2 out", 14)
fig.text(505, 236, "O in, O_2 out", 14)
fig.text(505, 270, "net: O + O_3 gives 2 O_2", 14, RED)
fig.save(__file__)
