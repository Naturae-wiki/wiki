"""Left: thermodynamic cycle behind Kirchhoff's law. Right: enthalpy of H2 + 1/2 O2 -> H2O(g)
from 298 to 2000 K, with heat capacities of ideal gases (rigid rotor, harmonic vibrations)
and with the reaction heat capacity kept at its 298 K value.
Used in general-chemistry/thermochemistry/kirchhoffs-law-of-thermochemistry.
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

R, C2, T0, H0 = 8.314462618, 1.438777, 298.15, -241.82       # J/(mol K), cm K, K, kJ/mol
# stoichiometric number, Cp without vibrations in units of R, vibrations in 1/cm
GASES = [(1, 4.0, [3657, 1595, 3756]), (-1, 3.5, [4401]), (-0.5, 3.5, [1568])]


def cp(T):
    total = 0
    for nu, base, waves in GASES:
        xs = [C2 * w / T for w in waves]
        total += nu * R * (base + sum(x * x * exp(x) / (exp(x) - 1) ** 2 for x in xs))
    return total


def enthalpy(T):
    vib = lambda w, t: C2 * w / (exp(C2 * w / t) - 1)
    return H0 + sum(nu * R * (base * (T - T0) + sum(vib(w, T) - vib(w, T0) for w in waves))
                    for nu, base, waves in GASES) / 1000


constant = lambda T: H0 + cp(T0) * (T - T0) / 1000

fig = Svg(660, 350, 14)
fig.text(155, 28, "Two routes at the same pressure", 15, weight="bold")
for x, y, s in ((20, 70, "reactants, T_2"), (190, 70, "products, T_2"),
                (20, 260, "reactants, T_1"), (190, 260, "products, T_1")):
    fig.rect(x, y, 104, 36, rx=5)
    fig.text(x + 52, y + 23, s)
fig.arrow(127, 88, 187, 88, RED, 2)
fig.text(157, 60, "Δ_rH(T_2)", 14, RED)
fig.arrow(72, 109, 72, 257, BLUE, 2, "6 3")
fig.text(82, 172, "1. cool", 14, BLUE, "start")
fig.text(82, 192, "reactants", 14, BLUE, "start")
fig.arrow(127, 278, 187, 278, BLUE, 2, "6 3")
fig.text(157, 316, "2. react: Δ_rH(T_1)", 14, BLUE)
fig.arrow(242, 257, 242, 109, BLUE, 2, "6 3")
fig.text(232, 172, "3. warm", 14, BLUE, "end")
fig.text(232, 192, "products", 14, BLUE, "end")
fig.line(318, 20, 318, 335, width=1, dash="4 4")

X = lambda T: 385 + (T - 200) * 0.138
Y = lambda h: 60 + (-240 - h) * 12
fig.text(330, 28, "Δ_rH° (kJ/mol), H_2 + ½ O_2 → H_2O(g)", 14, anchor="start")
fig.line(385, 300, 645, 300)
fig.line(385, 300, 385, 50)
for T in (500, 1000, 1500, 2000):
    fig.line(X(T), 300, X(T), 305)
    fig.text(X(T), 321, str(T), 13)
for h in (-240, -245, -250, -255, -260):
    fig.line(380, Y(h), 385, Y(h))
    fig.text(377, Y(h) + 5, f"−{-h}", 13, anchor="end")
fig.text(515, 342, "temperature (K)", 13)
grid = [T0 + (2000 - T0) * i / 60 for i in range(61)]
fig.path([(X(T), Y(constant(T))) for T in (T0, 2000)], RED, 2, "6 4")
fig.path([(X(T), Y(enthalpy(T))) for T in grid], INK, 2.2)
fig.circle(X(T0), Y(H0), 4, INK)
fig.text(X(T0) + 8, Y(H0) - 6, "table value, 298 K", 13, anchor="start")
fig.text(645, Y(-248.6), "C_p varies with T", 13, anchor="end")
fig.text(X(1180), Y(-255.5), "C_p constant", 13, RED, "end")
fig.save(__file__)
print({T: (round(cp(T), 2), round(enthalpy(T), 2), round(constant(T), 2)) for T in (T0, 1000, 2000)})
