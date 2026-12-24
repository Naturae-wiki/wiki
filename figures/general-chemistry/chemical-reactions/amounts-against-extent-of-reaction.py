"""Amounts of substance against the extent of reaction for CaCO3 + 2 HCl -> CaCl2 + CO2 + H2O,
starting from 5.00 g of CaCO3 and 3.00 g of HCl: the limiting reactant ends the reaction.

Used in content/general-chemistry/chemical-reactions/stoichiometry.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

n_c, n_h = 5.00 / 100.087 * 1000, 3.00 / 36.461 * 1000  # mmol
xi_max = min(n_c, n_h / 2)

fig = Svg(660, 380)
X = lambda xi: 80 + xi * 10
Y = lambda n: 320 - n * 3.2

fig.rect(X(xi_max), Y(90), X(55) - X(xi_max), 320 - Y(90), fill="#ece5d6", stroke="none")
fig.line(X(0), Y(0), X(55), Y(0))
fig.line(X(0), Y(0), X(0), Y(90))
for v in range(0, 51, 10):
    fig.line(X(v), Y(0), X(v), Y(0) + 5, width=1.2)
    fig.text(X(v), Y(0) + 20, str(v), 13)
for v in range(0, 81, 20):
    fig.line(X(0) - 5, Y(v), X(0), Y(v), width=1.2)
    fig.text(X(0) - 9, Y(v) + 5, str(v), 13, anchor="end")
fig.text(X(27.5), 362, "extent of reaction ξ / mmol", 14)
fig.raw(f'<g transform="translate(28 {Y(45):.0f}) rotate(-90)">')
fig.text(0, 0, "amount of substance n / mmol", 14)
fig.raw("</g>")

fig.path([(X(0), Y(n_h)), (X(xi_max), Y(n_h - 2 * xi_max))], RED, 2.6)
fig.path([(X(0), Y(n_c)), (X(xi_max), Y(n_c - xi_max))], BLUE, 2.6, dash="9 5")
fig.path([(X(xi_max), Y(n_c - xi_max)), (X(n_c), Y(0))], BLUE, 1.6, dash="2 5")
fig.path([(X(0), Y(0)), (X(xi_max), Y(xi_max))], GREEN, 2.6, dash="14 4 3 4")
fig.line(X(xi_max), Y(0), X(xi_max), Y(76), INK, 1.4)
fig.circle(X(xi_max), Y(0), 4.5, fill=RED, stroke="none")
fig.circle(X(xi_max), Y(n_c - xi_max), 4.5, fill=BLUE, stroke="none")
fig.circle(X(xi_max), Y(xi_max), 4.5, fill=GREEN, stroke="none")

fig.text(X(10.5), Y(66), "HCl, slope −2", 14, RED, "start")
fig.text(X(1.5), Y(28), "CaCO_3, slope −1", 14, BLUE, "start")
fig.text(X(38), Y(44), "CO_2, slope +1", 14, GREEN, "end")
fig.text(X(xi_max) - 8, Y(80), f"ξ_{{max}} = {xi_max:.1f}", 14, INK, "end")
fig.text(X(48.3), Y(80), "not reached:", 13)
fig.text(X(48.3), Y(75), "no HCl left", 13)
fig.text(X(xi_max) + 8, Y(xi_max) + 5, f"{xi_max:.1f}", 14, GREEN, "start")
fig.text(X(xi_max) + 8, Y(n_c - xi_max) - 4, f"{n_c - xi_max:.1f} left", 14, BLUE, "start")
fig.save(__file__)
