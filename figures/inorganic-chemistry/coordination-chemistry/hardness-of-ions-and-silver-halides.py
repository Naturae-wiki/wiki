"""Absolute hardness (I - A)/2 of ten cations, and Gibbs energy of formation of silver halides from aqueous ions.

Ionisation energies in eV (NIST values, from the mendeleev package); solubility products at 25 °C from Chemistry 2e.
Used by content/inorganic-chemistry/coordination-chemistry/hard-and-soft-acids-and-bases.md
"""
import sys
from math import log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

IONS = [("Al^{3+}", 28.448, 119.992), ("Mg^{2+}", 15.035, 80.144), ("Na^+", 5.139, 47.286),
        ("Ca^{2+}", 11.872, 50.913), ("Zn^{2+}", 17.964, 39.723), ("Cd^{2+}", 16.908, 37.468),
        ("Hg^{2+}", 18.757, 34.49), ("Ag^+", 7.576, 21.484), ("Cu^+", 7.726, 20.292)]
IONS.insert(1, ("Li^+", 5.392, 75.640))
IONS.sort(key=lambda t: t[1] - t[2])
KSP = [("AgCl", 1.6e-10, "Cl: 4.7 eV"), ("AgBr", 5.0e-13, "Br: 4.2 eV"), ("AgI", 1.5e-16, "I: 3.7 eV")]
RT = 8.314e-3 * 298.15

fig = Svg(660, 350, font=13)
fig.text(170, 22, "Hardness of the ion, η in eV", 14, weight="bold")
for i, (name, a, b) in enumerate(IONS):
    eta, y = (b - a) / 2, 40 + 28 * i
    soft = name in ("Hg^{2+}", "Ag^+", "Cu^+", "Cd^{2+}")
    col = RED if soft else BLUE
    fig.text(52, y + 15, name, 14, anchor="end")
    fig.rect(62, y, 4.6 * eta, 19, fill="none" if soft else "#dde7ee", stroke=col)
    fig.text(68 + 4.6 * eta, y + 14, f"{eta:.1f}", 13, col, "start")
fig.line(62, 34, 62, 322)
fig.text(130, 340, "filled: hard or borderline; open: soft", 13, anchor="middle")

fig.text(500, 22, "Ag^+(aq) + X^−(aq) → AgX(s)", 14, weight="bold")
Y0, S = 60, 2.35
fig.line(375, Y0, 640, Y0)
fig.text(382, Y0 - 8, "ions in water", 13, anchor="start")
for i, (name, k, h) in enumerate(KSP):
    g, x = RT * log(k), 425 + 82 * i
    fig.arrow(x, Y0, x, Y0 - S * g, RED)
    fig.line(x - 28, Y0 - S * g, x + 28, Y0 - S * g, width=3)
    fig.text(x, Y0 - S * g + 19, name, 14, weight="bold")
    fig.text(x, Y0 - S * g + 37, f"−{-g:.0f} kJ/mol", 13)
fig.text(500, 338, "halogen atom: " + KSP[0][2] + ", " + KSP[1][2] + ", " + KSP[2][2].replace(" eV", " eV"), 13)
fig.save(__file__)
