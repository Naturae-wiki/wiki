"""Enthalpy, T x entropy and Gibbs energy of unfolding of a model protein against temperature.

Model values: enthalpy 300 kJ/mol at the midpoint 60 C, constant heat capacity change 6 kJ/(mol K).
Used by content/biochemistry/biomolecules/protein-tertiary-and-quaternary-structure.md
"""
import sys
from math import log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

TM, HM, CP = 333.15, 300.0, 6.0


def enthalpy(t):
    return HM + CP * (t - TM)


def t_entropy(t):
    return t * (HM / TM + CP * log(t / TM))


X = lambda c: 80 + c * 6.7
Y = lambda g: 300 - g * 0.6

fig = Svg(660, 400)
fig.rect(X(0), Y(450), X(80) - X(0), Y(-90) - Y(450), width=1.2)
for g in range(0, 401, 100):
    fig.line(X(0) - 5, Y(g), X(0), Y(g), width=1.2)
    fig.text(X(0) - 9, Y(g) + 5, str(g), anchor="end")
for c in range(0, 81, 20):
    fig.line(X(c), Y(-90), X(c), Y(-90) + 5, width=1.2)
    fig.text(X(c), Y(-90) + 20, str(c))
fig.line(X(0), Y(0), X(80), Y(0), width=1, dash="2 4")
fig.line(X(60), Y(-90), X(60), Y(450), width=1, dash="2 4")
temps = [i for i in range(0, 81)]
for f, color, dash in ((enthalpy, BLUE, "9 4"), (t_entropy, GREEN, "2 4"),
                       (lambda t: enthalpy(t) - t_entropy(t), RED, None)):
    fig.path([(X(c), Y(f(c + 273.15))) for c in temps], color, 2.5, dash)
fig.text(X(40), 392, "temperature / °C")
fig.text(X(0), 20, "kJ/mol", anchor="start")
fig.text(X(38), Y(205), "ΔH (dashed)", color=BLUE, anchor="end")
fig.text(X(40), Y(105), "TΔS (dotted)", color=GREEN, anchor="start", size=13)
fig.text(X(25), Y(20) + 32, "ΔG = ΔH − TΔS", color=RED, weight="bold")
fig.text(X(60) + 8, Y(-70), "T_m = 60 °C", anchor="start", size=13)
fig.save(__file__)
for c in (0, 25, 60, 70):
    t = c + 273.15
    print(c, enthalpy(t), t_entropy(t), enthalpy(t) - t_entropy(t))
