"""Amounts of ions and of solid AgCl while 0.100 mol/L AgNO3 is added to 50.0 mL of 0.0400 mol/L CaCl2.

Used by general-chemistry/chemical-reactions/precipitation-reactions. Precipitation is taken as complete.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

CA, CL = 50.0 * 0.0400, 2 * 50.0 * 0.0400  # mmol at the start
C_AG = 0.100                               # mmol per mL
END = CL / C_AG                            # mL at the equivalence point

fig = Svg(660, 370)
X = lambda v: 75 + 5.6 * v
Y = lambda n: 310 - 42 * n
for n in range(0, 7):
    fig.line(X(0), Y(n), X(70), Y(n), "#ddd6c8", 1)
    fig.text(X(0) - 9, Y(n) + 5, str(n), 13, anchor="end")
for v in range(0, 71, 10):
    fig.line(X(v), Y(0), X(v), Y(0) + 5)
    fig.text(X(v), Y(0) + 20, str(v), 13)
fig.line(X(0), Y(0), X(70), Y(0))
fig.line(X(0), Y(0), X(0), Y(6.3))
fig.text(X(35), Y(0) + 44, "volume of AgNO_3 solution added / mL", 14)
fig.text(X(0) - 45, 22, "amount / mmol", 14, anchor="start")

V = [70 * i / 70 for i in range(71)]
curves = [
    (lambda v: max(CL - C_AG * v, 0), BLUE, None),
    (lambda v: max(C_AG * v - CL, 0), RED, "3 4"),
    (lambda v: CA, GREEN, "10 4"),
    (lambda v: C_AG * v, OCHRE, "10 4 2 4"),
    (lambda v: min(C_AG * v, CL), INK, None),
]
for f, color, dash in curves:
    fig.path([(X(v), Y(f(v))) for v in (0, END, 60)], color, 3.4 if color == INK else 2.2, dash)
fig.line(X(END), Y(0), X(END), Y(5.6), INK, 1, "2 4")
fig.text(X(END), Y(5.6) - 8, "all chloride used: 40 mL", 13)
x = X(60) + 8
fig.text(x, Y(6) + 5, "NO_3^− (spectator)", 14, OCHRE, "start", box=True)
fig.text(x, Y(4) + 5, "solid AgCl", 14, INK, "start", weight="bold", box=True)
fig.text(x, Y(2) + 14, "Ag^+ (in excess)", 14, RED, "start", box=True)
fig.text(x, Y(2) - 7, "Ca^{2+} (spectator)", 14, GREEN, "start", box=True)
fig.text(X(3), Y(3.75) - 12, "Cl^− (consumed)", 14, BLUE, "start", box=True)
fig.save(__file__)
