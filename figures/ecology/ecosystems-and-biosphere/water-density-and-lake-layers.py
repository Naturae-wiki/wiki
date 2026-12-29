"""Density of fresh water against temperature (fitted formula of Tilton and Taylor, 1 atm), and
illustrative temperature profiles of a deep temperate lake in spring, summer and winter.
Used by content/ecology/ecosystems-and-biosphere/aquatic-ecosystems.md
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE


def rho(t):
    return 1000 * (1 - (t + 288.9414) / (508929.2 * (t + 68.12963)) * (t - 3.9863) ** 2)


fig = Svg(660, 380, 13)
# left: density
X = lambda t: 62 + t * 9.4
Y = lambda r: 60 + (1000 - r) * 82
fig.text(180, 24, "Density of fresh water", 14, weight="bold")
fig.line(62, 50, 62, 322)
fig.line(62, 322, 306, 322)
for r in (997, 998, 999, 1000):
    fig.line(57, Y(r), 62, Y(r))
    fig.text(54, Y(r) + 4, str(r), anchor="end")
for t in (0, 5, 10, 15, 20, 25):
    fig.line(X(t), 322, X(t), 327)
    fig.text(X(t), 343, str(t))
fig.text(180, 366, "temperature (°C)")
fig.text(68, 46, "kg/m^3", anchor="start")
fig.path([(X(t * 25 / 70), Y(rho(t * 25 / 70))) for t in range(71)], BLUE, 2.4)
fig.line(X(3.98), Y(1000), X(3.98), 322, INK, 1, "3 4")
fig.text(X(3.98) + 6, 312, "4 °C: densest", anchor="start")
for a in (4, 24):
    for t in (a, a + 1):
        fig.circle(X(t), Y(rho(t)), 3.5, fill=RED, stroke=RED)
fig.text(X(6), Y(1000) + 2, "4 to 5 °C: %.3f lost" % (rho(4) - rho(5)), color=RED, anchor="start")
fig.text(X(23.2), Y(997.3) - 5, "24 to 25 °C: %.2f lost" % (rho(24) - rho(25)), color=RED, anchor="end")

# right: profiles
x0, x1 = 390, 640
U = lambda t: x0 + t * 10
V = lambda z: 60 + z * 13.1
fig.text(515, 24, "A deep temperate lake", 14, weight="bold")
fig.line(x0, 60, x0, 322)
fig.line(x0, 60, x1, 60)
for z in (0, 5, 10, 15, 20):
    fig.line(x0 - 5, V(z), x0, V(z))
    fig.text(x0 - 8, V(z) + 4, str(z), anchor="end")
for t in (0, 5, 10, 15, 20):
    fig.line(U(t), 55, U(t), 60)
    fig.text(U(t), 50, str(t))
fig.text(515, 366, "temperature (°C, top scale); depth in metres")
zs = [20 * i / 60 for i in range(61)]
fig.path([(U(8 + 14 / (1 + exp((z - 8) / 0.7))), V(z)) for z in zs], RED, 2.4)
fig.path([(U(4), V(z)) for z in zs], GREEN, 2.4, "8 4")
fig.path([(U(4 - 4 * exp(-z / 1.2)), V(z)) for z in zs], BLUE, 2.4, "2 4")
fig.text(U(21), V(3), "summer", color=RED, anchor="end")
fig.text(U(18.6), V(8) + 4, "thermocline", anchor="start")
fig.text(U(8.8), V(14), "deep water, cut off", anchor="start")
fig.text(U(8.8), V(14) + 17, "from the air", anchor="start")
fig.line(U(4.4), 334, U(6), 334, GREEN, 2.4, "8 4")
fig.text(U(6.5), 338, "spring, autumn", color=GREEN, anchor="start")
fig.line(U(16.6), 334, U(18.6), 334, BLUE, 2.4, "2 4")
fig.text(U(19.1), 338, "winter", color=BLUE, anchor="start")
fig.save(__file__)
