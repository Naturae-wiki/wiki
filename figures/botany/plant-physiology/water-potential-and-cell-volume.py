"""Hofler diagram computed for a model cell: solute potential, pressure potential and their sum
against relative cell volume, with the equilibrium in 0.3 mol/L sucrose marked.
Used by botany/plant-physiology/water-potential."""
import sys
from math import sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

PI0, E = 1.0, 10.0                                   # MPa: osmotic pressure at zero turgor, wall stiffness
FULL = (E + sqrt(E * E + 4 * E * PI0)) / (2 * E)     # v at full turgor: E(v-1) = PI0/v
ps = lambda v: -PI0 / v
pp = lambda v: E * max(0.0, v - 1)
OUT = -8.314 * 298 * 300 / 1e6                       # 0.3 mol/L sucrose, ideal
a, b = 0.5, FULL
for _ in range(60):
    m = (a + b) / 2
    a, b = (m, b) if ps(m) + pp(m) < OUT else (a, m)
VEQ = a

fig = Svg(660, 410, font=13)
T = fig.text
X = lambda q: 80 + (q - 0.75) / 0.25 * 420           # q = volume / volume at full turgor
Y = lambda p: 40 + (1.0 - p) / 2.4 * 310
q0 = 1 / FULL
fig.rect(X(.75), Y(1), X(q0) - X(.75), Y(-1.4) - Y(1), "#efe6d3", "none")
fig.line(X(.75), Y(1), X(.75), Y(-1.4))
fig.line(X(.75), Y(0), X(1), Y(0), width=0.7)
fig.line(X(.75), Y(-1.4), X(1), Y(-1.4))
for k in (1, .5, 0, -.5, -1):
    fig.line(X(.75) - 5, Y(k), X(.75), Y(k))
    T(X(.75) - 9, Y(k) + 4.5, f"{k:.1f}".replace("-", "\u2212"), anchor="end")
for q in (.75, .8, .85, .9, .95, 1):
    fig.line(X(q), Y(-1.4), X(q), Y(-1.4) + 5)
    T(X(q), Y(-1.4) + 20, f"{q:.2f}")
T(X(.875), Y(-1.4) + 42, "cell volume / volume at full turgor")
T(X(.75) - 60, 24, "potential (MPa)", anchor="start")
qs = [.75 + .25 * i / 70 for i in range(71)]
fig.path([(X(q), Y(ps(q * FULL))) for q in qs], BLUE, 2.2, "8 4")
fig.path([(X(.75), Y(0)), (X(q0), Y(0)), (X(1), Y(pp(FULL)))], RED, 2.2, "2 4")
right = [q0 + (1 - q0) * i / 60 for i in range(61)]
fig.path([(X(q), Y(ps(q * FULL) + pp(q * FULL))) for q in right], INK, 3)
T(X(1) + 8, Y(pp(FULL)) + 5, "pressure, \u03a8_p", color=RED, anchor="start")
T(X(1) + 8, Y(0) + 5, "total, \u03a8", anchor="start", weight="bold")
T(X(1) + 8, Y(ps(FULL)) + 5, "solute, \u03a8_s", color=BLUE, anchor="start")
T(X(.832), Y(.62), "no turgor")
T(X(.832), Y(.62) + 18, "\u03a8 = \u03a8_s")
T(X(.945), Y(.86), "turgid")
fig.circle(X(VEQ / FULL), Y(OUT), 5, OCHRE, INK)
fig.line(X(VEQ / FULL) + 6, Y(OUT), X(.962), Y(OUT), INK, 1)
T(X(.964), Y(OUT) + 5, "cell in 0.3 mol/L sucrose", anchor="start")
fig.save(__file__)
print(q0, VEQ / FULL, OUT, ps(VEQ), pp(VEQ))
