"""Oxidation-number ladder for the reaction of one permanganate ion with five iron(II) ions in acid.

Used by general-chemistry/chemical-reactions/redox-reactions. Oxidation numbers are computed from
the formulas (oxygen at -2) and the number of iron ions from the electron balance.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

MN_START = -1 - 4 * (-2)   # charge of MnO4- minus four oxygens at -2
MN_END, FE_START, FE_END = 2, 2, 3
GAIN = MN_START - MN_END
N_FE = GAIN // (FE_END - FE_START)
assert N_FE * (FE_END - FE_START) == GAIN == 5

fig = Svg(660, 390)
Y = lambda n: 345 - 41 * (n - 1)
for n in range(1, 8):
    fig.line(80, Y(n), 640, Y(n), "#ddd6c8", 1)
    fig.text(68, Y(n) + 5, f"+{n}", 14, anchor="end")
fig.text(22, 30, "oxidation number", 14, anchor="start")

# manganese: one atom falls five steps
x = 170
fig.text(x, Y(MN_START) - 14, "Mn in MnO_4^−", 15, BLUE, weight="bold")
for n in range(MN_START, MN_END, -1):
    fig.arrow(x, Y(n) + 2, x, Y(n - 1) - 1, BLUE, 2.4)
    fig.text(x - 14, (Y(n) + Y(n - 1)) / 2 + 5, "+ e^−", 13, BLUE, "end")
fig.text(x, Y(MN_END) + 21, "Mn^{2+}", 15, BLUE, weight="bold")
fig.text(x + 18, Y(4.5) - 4, "reduction:", 14, BLUE, "start", box=True)
fig.text(x + 18, Y(4.5) + 14, f"gains {GAIN} e^−", 14, BLUE, "start", box=True)

# iron: five atoms rise one step each
for k in range(N_FE):
    xf = 390 + 52 * k
    fig.arrow(xf, Y(FE_START) - 1, xf, Y(FE_END) + 2, RED, 2.4)
    fig.text(xf, Y(FE_START) + 21, "Fe^{2+}", 14, RED)
    fig.text(xf, Y(FE_END) - 9, "Fe^{3+}", 14, RED)
fig.text(494, Y(4) + 5, f"oxidation: {N_FE} ions lose 1 e^− each", 14, RED, box=True)

fig.curved(494, Y(4) - 16, 440, Y(6.4), 300, Y(5), INK, 1.8)
fig.text(488, Y(6) + 5, "5 electrons in all", 14, INK, "start", box=True)
fig.save(__file__)
