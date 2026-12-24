"""Stacked partial pressures during 2 CO + O2 -> 2 CO2 at constant volume and temperature,
from 0.60 bar of CO and 0.50 bar of O2 (ideal gases): the total falls until CO runs out.

Used in content/general-chemistry/chemical-reactions/gas-stoichiometry.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

P_CO, P_O2 = 0.60, 0.50          # bar
P_MAX = min(P_CO / 2, P_O2)      # extent expressed as a pressure, xi RT/V

fig = Svg(660, 380)
X = lambda f: 90 + f * 400       # f = fraction of the largest extent
Y = lambda p: 320 - p * 225


def layers(f):
    e = f * P_MAX
    return [("CO_2", 2 * e), ("O_2", P_O2 - e), ("CO", P_CO - 2 * e)]


low = [0.0, 0.0]
for k, (color, fill) in enumerate(((GREEN, "#d5dfc6"), (BLUE, "#cbd8e0"), (RED, "#e6cdc6"))):
    ends = [layers(0)[k][1], layers(1)[k][1]]
    high = [a + b for a, b in zip(low, ends)]
    fig.path([(X(0), Y(low[0])), (X(0), Y(high[0])), (X(1), Y(high[1])), (X(1), Y(low[1]))],
             color, 1.4, fill=fill, close=True)
    low = high
fig.path([(X(0), Y(low[0])), (X(1), Y(low[1]))], INK, 3)

fig.line(X(0), Y(0), X(1), Y(0))
fig.line(X(0), Y(0), X(0), Y(1.25))
for k in range(5):
    fig.line(X(k / 4), Y(0), X(k / 4), Y(0) + 5, width=1.2)
    fig.text(X(k / 4), Y(0) + 20, f"{25 * k} %", 13)
for k in range(0, 7):
    fig.line(X(0) - 5, Y(k / 5), X(0), Y(k / 5), width=1.2)
    fig.text(X(0) - 9, Y(k / 5) + 5, f"{k / 5:.1f}", 13, anchor="end")
fig.text(X(0.5), 362, "CO consumed", 14)
fig.raw(f'<g transform="translate(34 {Y(0.6):.0f}) rotate(-90)">')
fig.text(0, 0, "pressure / bar", 14)
fig.raw("</g>")
fig.text(X(0.15), Y(0.78), "CO", 16, RED, weight="bold")
fig.text(X(0.42), Y(0.42), "O_2", 16, BLUE, weight="bold")
fig.text(X(0.8), Y(0.2), "CO_2", 16, GREEN, weight="bold")
fig.text(X(0.55), Y(0.95) - 12, f"total: from {P_CO + P_O2:.2f} to {low[1]:.2f} bar", 14, anchor="start")
fig.text(X(1) + 12, Y(0.3) + 5, f"CO_2  {2 * P_MAX:.2f} bar", 14, GREEN, "start")
fig.text(X(1) + 12, Y(0.7) + 5, f"O_2  {P_O2 - P_MAX:.2f} bar", 14, BLUE, "start")
fig.text(X(1) + 12, Y(0.80) - 6, "CO  0", 14, RED, "start")
fig.save(__file__)
