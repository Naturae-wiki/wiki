"""Two Hess cycles drawn as enthalpy levels at 298.15 K, computed from tabulated values:
graphite to carbon dioxide directly or through carbon monoxide, and the combustion of
ethanol along a path through the elements.
Used in general-chemistry/thermochemistry/hess-law-and-enthalpies-of-formation.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, RED, BLUE, GREEN

C_CO2, CO_CO2 = -393.5, -283.0                      # combustion enthalpies, kJ/mol
CO2, WATER, ETHANOL = -393.51, -285.83, -277.6      # formation enthalpies, kJ/mol
C_CO = C_CO2 - CO_CO2
PRODUCTS = 2 * CO2 + 3 * WATER

fig = Svg(660, 390, 14)
sign = lambda v: f"{v:+.1f}".replace("-", "−")

# left: scale 0.6 px per kJ/mol
Y = lambda h: 85 - 0.6 * h
fig.text(155, 28, "Two routes to CO_2", 15, weight="bold")
fig.line(20, Y(0), 290, Y(0), width=2.4)
fig.text(155, Y(0) - 10, "C(graphite) + O_2(g)")
fig.line(150, Y(C_CO), 290, Y(C_CO), width=2.4)
fig.text(150, Y(C_CO) + 20, "CO(g) + ½ O_2(g)", anchor="start")
fig.line(20, Y(C_CO2), 290, Y(C_CO2), width=2.4)
fig.text(155, Y(C_CO2) + 21, "CO_2(g)")
fig.arrow(45, Y(0) + 3, 45, Y(C_CO2) - 3, RED)
fig.text(53, Y(-200), sign(C_CO2), color=RED, anchor="start")
fig.arrow(200, Y(0) + 3, 200, Y(C_CO) - 3, GREEN, dash="6 3")
fig.text(208, Y(C_CO / 2) + 5, sign(C_CO) + " (sought)", color=GREEN, anchor="start")
fig.arrow(200, Y(C_CO) + 30, 200, Y(C_CO2) - 3, BLUE)
fig.text(208, Y(-265), sign(CO_CO2), color=BLUE, anchor="start")

fig.line(315, 20, 315, 370, width=1, dash="4 4")

# right: scale 0.15 px per kJ/mol, zero at the elements
Z = lambda h: 85 - 0.15 * h
fig.text(490, 28, "Ethanol through the elements", 15, weight="bold")
fig.line(450, Z(0), 645, Z(0), width=2.4)
fig.text(547, Z(0) - 10, "2 C + 3 H_2 + 3.5 O_2")
fig.line(335, Z(ETHANOL), 500, Z(ETHANOL), width=2.4)
fig.text(335, Z(ETHANOL) + 20, "C_2H_5OH(l) + 3 O_2(g)", anchor="start")
fig.line(335, Z(PRODUCTS), 645, Z(PRODUCTS), width=2.4)
fig.text(490, Z(PRODUCTS) + 21, "2 CO_2(g) + 3 H_2O(l)")
fig.arrow(475, Z(ETHANOL) - 3, 475, Z(0) + 3, GREEN, dash="6 3")
fig.text(467, Z(ETHANOL / 2) + 5, sign(-ETHANOL), color=GREEN, anchor="end")
fig.arrow(575, Z(0) + 3, 575, Z(PRODUCTS) - 3, BLUE)
fig.text(583, Z(-900), sign(PRODUCTS), color=BLUE, anchor="start")
fig.arrow(365, Z(ETHANOL) + 30, 365, Z(PRODUCTS) - 3, RED)
fig.text(373, Z(-1050), sign(PRODUCTS - ETHANOL) + " (net)", color=RED, anchor="start")
fig.text(330, 384, "Numbers in kJ/mol; the vertical scales of the two panels differ", 13)
fig.save(__file__)
