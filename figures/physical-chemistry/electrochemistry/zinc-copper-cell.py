"""Zinc-copper galvanic cell with salt bridge: path of electrons in the wire and of ions in solution.

Used by physical-chemistry/electrochemistry/galvanic-cells. Schematic, not to scale.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

fig = Svg(660, 440)
TOP, BOTTOM, LEVEL = 190, 370, 220
# beakers and solutions
for x, fill in ((90, "#eeeae0"), (400, "#cfe0ea")):
    fig.rect(x, LEVEL, 170, BOTTOM - LEVEL, fill, "none", 0)
    fig.path([(x, TOP), (x, BOTTOM), (x + 170, BOTTOM), (x + 170, TOP)], INK, 2)
    fig.line(x, LEVEL, x + 170, LEVEL, "#8a94a0", 1)
# salt bridge: inverted U
fig.path([(205, 290), (205, 152), (455, 152), (455, 290), (431, 290), (431, 176), (229, 176), (229, 290)],
         OCHRE, 1.8, fill="#f3e3c3", close=True)
fig.text(330, 143, "salt bridge, KNO_3", 14)
# electrodes
fig.rect(120, 120, 26, 215, "#b9bcc0", INK, 1.5)
fig.rect(514, 120, 26, 215, "#d08a5e", INK, 1.5)
fig.text(133, 270, "Zn", 14, weight="bold")
fig.text(527, 270, "Cu", 14, weight="bold")
# outer circuit
fig.path([(133, 120), (133, 62), (300, 62)], INK, 2)
fig.path([(360, 62), (527, 62), (527, 120)], INK, 2)
fig.circle(330, 62, 30, "#ffffff", INK, 2)
fig.text(330, 67, "load", 14)
for x in (165, 415):
    fig.arrow(x, 47, x + 80, 47, RED, 2.2)
    fig.text(x + 40, 38, "e^−", 14, RED)
fig.text(108, 112, "−", 22, weight="bold")
fig.text(552, 112, "+", 22, weight="bold")
# ions
fig.arrow(148, 312, 186, 312, INK, 1.8)
fig.text(190, 330, "Zn^{2+}", 14, anchor="start")
fig.arrow(478, 312, 512, 312, INK, 1.8)
fig.text(474, 330, "Cu^{2+}", 14, anchor="end")
fig.arrow(278, 164, 236, 164, BLUE, 2, "6 4")
fig.text(283, 169, "NO_3^−", 14, BLUE, "start")
fig.arrow(382, 164, 424, 164, BLUE, 2)
fig.text(377, 169, "K^+", 14, BLUE, "end")
fig.text(175, 360, "ZnSO_4 (aq)", 13)
fig.text(485, 360, "CuSO_4 (aq)", 13)
fig.text(175, 396, "anode: oxidation", 15, weight="bold")
fig.text(175, 420, "Zn → Zn^{2+} + 2 e^−", 15)
fig.text(485, 396, "cathode: reduction", 15, weight="bold")
fig.text(485, 420, "Cu^{2+} + 2 e^− → Cu", 15)
fig.save(__file__)
