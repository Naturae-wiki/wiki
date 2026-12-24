"""Catalytic cycle of rhodium-catalysed hydroformylation, with valence electron counts.
Used by inorganic-chemistry/transition-metals-and-organometallics/organometallic-catalysis."""
import sys
from pathlib import Path
from math import cos, sin, radians
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

fig = Svg(660, 500)
CX, CY, RX, RY = 330, 250, 205, 185
# angle (clockwise from the top), formula with [Rh] = Rh(CO)L_2, oxidation state, electrons
NODES = [(0, "[Rh]–H", "I", 16), (60, "[Rh](H)(alkene)", "I", 18), (120, "[Rh]–CH_2CH_2R", "I", 16),
         (180, "[Rh](CO)–CH_2CH_2R", "I", 18), (240, "[Rh]–C(=O)CH_2CH_2R", "I", 16),
         (300, "[Rh](H)_2–C(=O)CH_2CH_2R", "III", 18)]


def at(a, k=1.0):
    return CX + k * RX * sin(radians(a)), CY - k * RY * cos(radians(a))


for a, s, ox, n in NODES:
    x, y = at(a)
    fig.text(x, y, s, 15, weight="bold")
    fig.text(x, y + 19, f"Rh({ox}), {n} e^−", 13, BLUE if n == 18 else INK)
# arcs between the nodes, start and end angles chosen to clear the labels
for a, b in ((22, 49), (71, 107), (131, 152), (208, 229), (253, 288), (311, 338)):
    pts = [at(a + (b - a) * i / 12) for i in range(13)]
    fig.path(pts[:-1], INK, 1.8)
    fig.arrow(*pts[-2], *pts[-1], width=1.8)
fig.text(482, 97, "1  + CH_2=CHR", 14, GREEN, "start")
fig.text(520, 254, "2  insertion", 14, INK, "end")
fig.text(486, 412, "3  + CO", 14, GREEN, "start")
fig.text(172, 412, "4  insertion of CO", 14, INK, "end")
fig.text(140, 254, "5  + H_2 (oxidative addition)", 14, GREEN, "start")
fig.text(178, 84, "6  − RCH_2CH_2CHO", 14, RED, "end")
fig.text(178, 103, "(reductive elimination)", 13, RED, "end")
fig.text(330, 486, "[Rh] = Rh(CO)L_2, L = phosphine", 13)
fig.save(__file__)
