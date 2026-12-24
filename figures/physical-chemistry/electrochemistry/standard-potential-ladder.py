"""Ladder of standard electrode potentials at 25 °C with two cell voltages read as distances.

Used by physical-chemistry/electrochemistry/standard-electrode-potentials.
Values in volts from Chemistry 2e, module m68870.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

COUPLES = [("F_2", "F^−", 2.866), ("Cl_2", "Cl^−", 1.358), ("Ag^+", "Ag", 0.7996), ("Cu^{2+}", "Cu", 0.337),
           ("H^+", "H_2", 0.0), ("Fe^{2+}", "Fe", -0.447), ("Zn^{2+}", "Zn", -0.7618), ("Al^{3+}", "Al", -1.662),
           ("Mg^{2+}", "Mg", -2.372), ("Li^+", "Li", -3.04)]
V = {ox: e for ox, _, e in COUPLES}
fig = Svg(660, 560)
y = lambda e: 290 - 76 * e

fig.text(62, 22, "E° / V", 14, italic=True)
fig.line(80, y(3.2), 80, y(-3.3), INK, 1.6)
for e in range(-3, 4):
    fig.line(74, y(e), 80, y(e))
    fig.text(68, y(e) + 5, f"{e:+d}".replace("-", "−") if e else "0", 13, anchor="end")
fig.text(175, 22, "oxidised form", 14, weight="bold")
fig.text(325, 22, "reduced form", 14, weight="bold")
for ox, red, e in COUPLES:
    ref = ox == "H^+"
    fig.line(80, y(e), 146, y(e), INK, 1.2, "3 4")
    fig.line(206, y(e), 296, y(e), INK, 2.6 if ref else 1.6)
    fig.text(176, y(e) + 5, ox, 15)
    fig.text(302, y(e) + 5, red, 15, anchor="start")
    fig.text(345, y(e) + 5, f"{e:+.2f}".replace("-", "−") if e else "0 (reference)", 13, anchor="start")
for x, hi, lo, color, name in ((462, "Ag^+", "Cu^{2+}", BLUE, "Ag/Cu"), (462, "Cu^{2+}", "Zn^{2+}", RED, "Cu/Zn")):
    fig.line(398 if hi != "x" else x, y(V[hi]), x + 8, y(V[hi]), color, 1, "2 4")
    fig.line(398, y(V[lo]), x + 8, y(V[lo]), color, 1, "2 4")
    fig.arrow(x, y(V[lo]) - 2, x, y(V[hi]) + 2, color, 2, None, True)
    fig.text(x + 14, (y(V[hi]) + y(V[lo])) / 2 + 5, f"{name} cell: {V[hi] - V[lo]:.2f} V", 14, color, "start")
fig.arrow(610, y(1.25), 610, y(2.9), INK, 1.8)
fig.text(598, y(2.4), "oxidised form:", 13, anchor="end")
fig.text(598, y(2.4) + 18, "stronger oxidant", 13, anchor="end")
fig.arrow(610, y(-1.4), 610, y(-3.05), INK, 1.8)
fig.text(598, y(-2.3), "reduced form:", 13, anchor="end")
fig.text(598, y(-2.3) + 18, "stronger reductant", 13, anchor="end")
fig.save(__file__)
