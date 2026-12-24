"""Jablonski diagram: singlet states S0, S1, S2 and triplet T1 with some vibrational levels, radiative
processes (solid arrows) and non-radiative ones (wavy arrows). Energies are schematic.

Used by content/physical-chemistry/photochemistry/fluorescence-and-phosphorescence.md
"""
import sys
from math import atan2, cos, hypot, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 440)


def state(x1, x2, y, name, n, side):
    """Electronic state: thick lowest level at y and n thinner vibrational levels above it."""
    fig.line(x1, y, x2, y, INK, 3)
    for v in range(1, n + 1):
        fig.line(x1, y - 13 * v, x2, y - 13 * v, "#8d867c", 1.1)
    fig.text(x1 - 10 if side < 0 else x2 + 10, y + 5, name, 17, INK, "end" if side < 0 else "start", "bold")


def wavy(x1, y1, x2, y2, color, amp=3.5, wave=11):
    d, a = hypot(x2 - x1, y2 - y1), atan2(y2 - y1, x2 - x1)
    n = int((d - 9) / 2) + 1
    pts = [(x1 + t * cos(a) - amp * sin(2 * pi * t / wave) * sin(a), y1 + t * sin(a) + amp * sin(2 * pi * t / wave) * cos(a))
           for t in ((d - 9) * i / n for i in range(n + 1))]
    fig.path(pts, color, 1.7)
    fig._head(x2, y2, a, color, 9)


S0, S1, S2, T1 = 400, 205, 95, 257
state(68, 618, S0, "S_0", 4, -1)
state(68, 425, S1, "S_1", 4, -1)
state(68, 240, S2, "S_2", 3, -1)
state(490, 618, T1, "T_1", 5, 1)
fig.arrow(95, S0, 95, S2 - 26, BLUE, 2.2)
fig.arrow(280, S0, 280, S1 - 39, BLUE, 2.2)
fig.text(103, 300, "absorption", 14, BLUE, "start", box=True)
fig.text(288, 300, "absorption", 14, BLUE, "start", box=True)
wavy(155, S2 - 26, 155, S2 - 1, OCHRE)
fig.text(166, S2 - 5 + 22, "VR", 14, OCHRE, "start", box=True)
wavy(210, S2, 210, S1 - 52, OCHRE)
fig.text(220, 132, "IC", 14, OCHRE, "start")
wavy(210, S1 - 50, 210, S1 - 2, OCHRE)
fig.text(222, S1 - 18, "VR", 14, OCHRE, "start", box=True)
fig.arrow(385, S1, 385, S0 - 26, GREEN, 2.2)
fig.text(377, 262, "fluorescence", 14, GREEN, "end")
wavy(426, S1, 489, S1, RED)
fig.text(457, S1 - 14, "ISC", 14, RED)
wavy(515, S1 + 1, 515, T1 - 2, OCHRE)
fig.text(526, T1 - 18, "VR", 14, OCHRE, "start", box=True)
fig.arrow(577, T1, 577, S0 - 13, RED, 2.2, "8 4")
fig.text(568, 325, "phosphorescence", 14, RED, "end", box=True)
fig.arrow(27, S0, 27, 50)
fig.raw(f'<text transform="translate(17 230) rotate(-90)" font-size="14" text-anchor="middle" fill="{INK}">energy</text>')
fig.text(250, 24, "singlet states (spins paired)", 14)
fig.text(552, 176, "triplet (spins parallel)", 14)
fig.text(338, 430, "straight arrows: a photon is absorbed or emitted;  wavy arrows: no photon", 14)
fig.save(__file__)
