"""Left: three contributions to the enthalpy of 1/2 X2 + e- -> X-(aq), relative to iodine. Right: equilibrium
pressure of chlorine over a solution with 0.10 mol/L hypochlorite plus hypochlorous acid and 0.10 mol/L chloride.

Data: enthalpies of formation, acid constant of HClO and potentials from Chemistry 2e (m68865, m68866, m68870),
electron affinities from the mendeleev package. Ideal solutions, 25 °C.
Used by inorganic-chemistry/main-group-elements/halogens.
"""
import sys
from math import exp, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

HAL = [("F", 79.4, 328.2, -332.6), ("Cl", 121.3, 348.6, -167.2), ("Br", 111.88, 324.5, -120.9), ("I", 106.84, 295.2, -55.19)]
part = lambda at, ea, hf: (at, -ea, hf - at + ea, hf)
REF = part(*HAL[3][1:])

fig = Svg(660, 370)
fig.text(12, 22, "Enthalpy relative to iodine / (kJ/mol)", 14, weight="bold", anchor="start")
Y = lambda h: 82 + 0.8 * -h
fig.line(48, Y(30), 48, Y(-300))
for h in (0, -100, -200, -300):
    fig.line(43, Y(h), 48, Y(h))
    fig.text(40, Y(h) + 5, str(h).replace("-", "−"), 13, anchor="end")
fig.line(48, Y(0), 325, Y(0), "#8d857a", 1)
STYLE = [(OCHRE, "#f1e3c8"), (BLUE, "#d3dfe7"), (RED, "#ead2cb")]
for i, (name, *d) in enumerate(HAL[:3]):
    x = 60 + 92 * i
    v = [a - b for a, b in zip(part(*d), REF)]
    for k in range(3):
        fig.rect(x + 25 * k, min(Y(0), Y(v[k])), 21, max(abs(Y(v[k]) - Y(0)), 1), STYLE[k][1], STYLE[k][0])
        fig.text(x + 25 * k + 10.5, Y(v[k]) + (16 if v[k] < 0 else -6), "abc"[k], 13, STYLE[k][0])
    fig.line(x - 3, Y(v[3]), x + 74, Y(v[3]), INK, 2.6)
    fig.text(x + 36, Y(v[3]) + 18, f"{v[3]:.0f}".replace("-", "−"), 14, weight="bold")
    fig.text(x + 36, 50, name, 16, weight="bold")
for k, s in enumerate(("a: forming the atom", "b: gaining the electron", "c: hydrating the ion")):
    fig.text(165, 262 + 19 * k, s, 13, STYLE[k][0], "start")
fig.text(165, 319, "thick line: total", 13, INK, "start")

fig.line(338, 15, 338, 355, "#c9c0b3", 1)
fig.text(352, 22, "log_{10} of p(Cl_2) / bar", 14, weight="bold", anchor="start")
KA, K = 2.9e-8, exp(-(1.611 - 1.35827) * 96485 / (8.314462618 * 298.15))
P = lambda ph: log10(0.10 * 10**-ph / (10**-ph + KA) * 10**-ph * 0.10 / K)
X, Z = lambda ph: 390 + 20 * (ph - 2), lambda q: 60 + 13 * (1 - q)
fig.path([(390, Z(1)), (390, Z(-19)), (640, Z(-19))], INK, 1.6)
for q in (0, -5, -10, -15):
    fig.line(385, Z(q), 390, Z(q))
    fig.text(381, Z(q) + 5, str(q).replace("-", "−"), 13, anchor="end")
for ph in range(2, 15, 2):
    fig.line(X(ph), Z(-19), X(ph), Z(-19) + 5)
    fig.text(X(ph), Z(-19) + 20, str(ph), 13)
fig.text(515, 361, "pH", 14)
fig.path([(X(2 + 12 * i / 70), Z(P(2 + 12 * i / 70))) for i in range(71)], RED, 2.4)
for ph in (3, 13):
    fig.circle(X(ph), Z(P(ph)), 4.5, RED, RED)
fig.text(X(3) + 12, Z(P(3)) + 2, "acidified: chlorine gas", 13, RED, "start")
fig.text(X(13) - 14, Z(P(13)) + 6, "base: no gas", 13, RED, "end")
c = -log10(KA)
fig.line(X(c), Z(-3), X(c), Z(-19), BLUE, 1.4, "5 4")
fig.text(X(c) - 6, Z(-13), "HClO", 14, BLUE, "end")
fig.text(X(c) + 8, Z(-13), "ClO^−", 14, BLUE, "start")
fig.save(__file__)
print(K, P(3), P(13), P(7), [[round(a - b) for a, b in zip(part(*h[1:]), REF)] for h in HAL])
