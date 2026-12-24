"""Enthalpy levels, to scale, of an exothermic and an endothermic reaction at 298.15 K:
combustion of methane (water as vapour or liquid) and formation of nitrogen monoxide.
Used in general-chemistry/thermochemistry/reaction-enthalpy.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

LIQUID, VAPORISATION, NO = -890.8, 44.01, 180.5  # kJ/mol
VAPOUR = LIQUID + 2 * VAPORISATION

fig = Svg(660, 380, 14)
Y = lambda h: 120 - 0.24 * h      # pixels from kJ/mol
minus = lambda v: f"{v:+.1f}".replace("-", "−")

fig.arrow(34, 350, 34, 50)
fig.text(24, 38, "H (scale: kJ/mol)", 13, anchor="start")
for h in (0, -200, -400, -600, -800):
    fig.line(30, Y(h), 38, Y(h))
    fig.text(44, Y(h) + 5, minus(h)[:-2] if h else "0", 13, anchor="start")

fig.text(230, 72, "Exothermic: heat flows out", 15, RED, weight="bold")
fig.line(100, Y(0), 400, Y(0), width=2.4)
fig.text(250, Y(0) - 9, "CH_4(g) + 2 O_2(g)")
fig.line(100, Y(VAPOUR), 245, Y(VAPOUR), width=2.4)
fig.text(172, Y(VAPOUR) + 20, "CO_2(g) + 2 H_2O(g)")
fig.line(255, Y(LIQUID), 400, Y(LIQUID), width=2.4)
fig.text(327, Y(LIQUID) + 20, "CO_2(g) + 2 H_2O(l)")
fig.arrow(120, Y(0) + 3, 120, Y(VAPOUR) - 3, RED)
fig.text(130, Y(-400), minus(VAPOUR) + " kJ/mol", 14, RED, "start")
fig.arrow(275, Y(0) + 3, 275, Y(LIQUID) - 3, RED)
fig.text(285, Y(-400), minus(LIQUID) + " kJ/mol", 14, RED, "start")

fig.line(430, 60, 430, 350, width=1, dash="4 4")
fig.text(545, 200, "Endothermic: heat flows in", 15, BLUE, weight="bold")
fig.line(450, Y(0), 545, Y(0), width=2.4)
fig.text(497, Y(0) + 20, "N_2(g) + O_2(g)")
fig.line(555, Y(NO), 645, Y(NO), width=2.4)
fig.text(600, Y(NO) - 9, "2 NO(g)")
fig.arrow(575, Y(0), 575, Y(NO) + 3, BLUE, dash="6 3")
fig.text(583, Y(NO / 2) + 5, minus(NO), 14, BLUE, "start")
fig.line(545, Y(0), 600, Y(0), width=1, dash="3 3")
fig.save(__file__)
