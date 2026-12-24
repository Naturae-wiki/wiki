"""Left: enthalpy of the bonds E-E and E-O for carbon and silicon. Right: Gibbs energy of MO2 + M -> 2 MO at 25 °C.

Data from Chemistry 2e: average bond enthalpies (module m68741), Si-O from the formation enthalpy of quartz, Gibbs
energies of formation (module m68865, red PbO).
Used by inorganic-chemistry/main-group-elements/carbon-group.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

SIO = (450.0 + 2 * 249.17 + 910.7) / 4
BONDS = [("C–C", 345, 0), ("C–O", 350, 1), ("Si–Si", 230, 0), ("Si–O", SIO, 1)]
G = {"C": (-137.15, -394.36), "Sn": (-256.9, -515.8), "Pb": (-188.93, -217.3)}

fig = Svg(660, 350)
fig.text(155, 22, "Bond enthalpy / (kJ/mol)", 14, weight="bold")
for i, (k, v, ox) in enumerate(BONDS):
    x, h = 30 + i * 62 + (22 if i > 1 else 0), v * 0.5
    fig.rect(x, 300 - h, 50, h, fill="#d3dfe7" if ox else "#ece4d6", stroke=BLUE if ox else INK)
    fig.text(x + 25, 292 - h, f"{v:.0f}", 13)
    fig.text(x + 25, 320, k, 15, weight="bold")
fig.line(20, 300, 300, 300, INK, 1.4)

fig.line(322, 20, 322, 335, "#c9c0b3", 1)
fig.text(492, 22, "MO_2 + M → 2 MO", 14, weight="bold")
fig.text(492, 42, "ΔG° / (kJ/mol) at 25 °C", 13)


def y(v):
    return 170 - v * 0.72


for i, (k, (mo, mo2)) in enumerate(G.items()):
    x, g = 365 + i * 98, 2 * mo - mo2
    c = BLUE if g < 0 else RED
    fig.rect(x, min(y(0), y(g)), 56, max(abs(y(g) - y(0)), 1), fill="#d3dfe7" if g < 0 else "#ead2cb", stroke=c)
    fig.text(x + 28, y(g) + (18 if g < 0 else -8), f"{g:+.0f}".replace("-", "−"), 13)
    fig.text(x + 28, y(0) + (-8 if g < 0 else 20), k, 15, weight="bold")
fig.line(345, y(0), 640, y(0), INK, 1.4)
fig.text(430, 238, "above the line:", 13, RED)
fig.text(430, 255, "M(+4) and M(0) favoured", 13, RED)
fig.text(430, 285, "below the line:", 13, BLUE)
fig.text(430, 302, "M(+2) favoured", 13, BLUE)
fig.save(__file__)
