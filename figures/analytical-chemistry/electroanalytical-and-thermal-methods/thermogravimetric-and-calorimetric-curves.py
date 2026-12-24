"""Left: calculated thermogravimetric curve of calcium oxalate monohydrate (exact mass steps, first-order
kinetics with illustrative parameters, 10 K/min) and its derivative. Right: schematic DSC curve of a
partly crystalline polymer. Used by
content/analytical-chemistry/electroanalytical-and-thermal-methods/thermal-analysis.md
"""
import sys
from math import exp, tanh
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

R, BETA = 8.314, 10 / 60
STEPS = [(90e3, 443.15, 12.33), (260e3, 763.15, 19.17), (210e3, 1013.15, 30.12)]  # E, peak T, loss/%

T, dT, a, tg = 298.15, 0.5, [0, 0, 0], []
A = [BETA * E / (R * Tp * Tp) * exp(E / R / Tp) for E, Tp, _ in STEPS]
while T < 1173.15:
    rate = [k * exp(-E / R / T) * (1 - x) for k, (E, _, _), x in zip(A, STEPS, a)]
    tg.append((T - 273.15, 100 - sum(x * s[2] for x, s in zip(a, STEPS)),
               sum(r * s[2] for r, s in zip(rate, STEPS)) * 60))
    a = [1 - (1 - x) * exp(-r / (1 - x) * dT / BETA) if x < 1 - 1e-9 else 1 for x, r in zip(a, rate)]
    T += dT

fig = Svg(660, 370)
X = lambda t: 62 + 0.32 * t
Y = lambda m: 45 + 2.5 * (105 - m)
fig.text(205, 24, "Thermogravimetry", 15, weight="bold")
fig.line(62, Y(5), 355, Y(5))
fig.line(62, Y(5), 62, 45)
for m in (20, 40, 60, 80, 100):
    fig.line(57, Y(m), 62, Y(m))
    fig.text(53, Y(m) + 4.5, str(m), 13, anchor="end")
for t in (0, 200, 400, 600, 800):
    fig.line(X(t), Y(5), X(t), Y(5) + 5)
    fig.text(X(t), Y(5) + 21, str(t), 13)
fig.text(205, 342, "temperature / °C", 13)
fig.text(14, 170, "mass / % of the initial mass", 13)
fig.parts[-1] = fig.parts[-1].replace("<text ", '<text transform="rotate(-90 14 170)" ')
pick = tg[::20]
fig.path([(X(t), Y(m)) for t, m, _ in pick], BLUE, 2.4)
fig.path([(X(t), Y(8 + 4 * d)) for t, _, d in pick], OCHRE, 1.8, "5 3")
fig.text(X(250), Y(91), "CaC_2O_4, 87.7%", 13, INK, "start")
fig.text(X(530), Y(72), "CaCO_3, 68.5%", 13, INK, "start")
fig.text(X(895), Y(29.5), "CaO, 38.4%", 13, INK, "end")
fig.text(X(330), Y(17), "rate of loss", 13, OCHRE)

# DSC, schematic, endothermic upward
X = lambda t: 400 + 0.86 * (t - 20)
Y = lambda h: 235 - 1.0 * h
g = lambda t, m, w: exp(-((t - m) / w) ** 2)
heat = lambda t: 10 + 9 * (1 + tanh((t - 78) / 5)) + 0.05 * (t - 20) - 62 * g(t, 135, 9) + 125 * g(t, 240, 10)
fig.text(520, 24, "Differential scanning calorimetry", 15, weight="bold")
fig.line(400, 307.5, 645, 307.5)
fig.line(400, 307.5, 400, 45)
for t in (50, 100, 150, 200, 250, 300):
    fig.line(X(t), 295 + 12.5, X(t), 312.5)
    fig.text(X(t), 328.5, str(t), 13)
fig.text(520, 354, "temperature / °C", 13)
fig.text(386, 170, "heat flow, endothermic up", 13)
fig.parts[-1] = fig.parts[-1].replace("<text ", '<text transform="rotate(-90 386 170)" ')
fig.path([(X(100 + i), Y(28 + 0.05 * (80 + i))) for i in (110, 180)], INK, 1.1, "3 3")
fig.path([(X(20 + 2.8 * i), Y(heat(20 + 2.8 * i))) for i in range(101)], RED, 2.4)
fig.text(X(82), Y(48), "glass transition", 13, INK)
fig.text(X(135), Y(-42), "crystallisation", 13, INK)
fig.text(X(222), Y(120), "melting", 13, INK, "end")
fig.save(__file__)
