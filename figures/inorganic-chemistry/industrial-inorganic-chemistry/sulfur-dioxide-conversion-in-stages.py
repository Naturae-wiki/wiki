"""Conversion of SO2 to SO3 against temperature: equilibrium curve and adiabatic lines of a staged converter.

Feed 10 % SO2, 11 % O2, 79 % N2 at 1 bar, ideal gases. Reaction SO2 + 1/2 O2 -> SO3 with dH = -98.9 kJ/mol and
dS = -94.0 J/(mol K) taken as constant (Chemistry 2e m68865). Temperature rise of a bed: 298 K times the conversion
gained, from a heat capacity of 33.2 J/(mol K). Beds enter at 430 °C and are drawn up to 97 % of the way to
equilibrium. After bed 3 the SO3 is absorbed and the curve for the remaining gas is the dashed one.
Used by inorganic-chemistry/industrial-inorganic-chemistry/sulfuric-acid-and-the-contact-process.
"""
import sys
from math import exp, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

R, RISE, T_IN = 8.314462618, 98890 * 10 / 3320, 430.0
K = lambda t: exp((98890 / (t + 273.15) - 94.04) / R)


def q(x, x0):
    """Reaction quotient at overall conversion x when the SO3 formed up to x0 has been removed."""
    n = 100 - 5 * x - 10 * x0
    return (x - x0) / (1 - x) / sqrt((11 - 5 * x) / n)


def bisect(f, lo, hi):
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) > 0 else (lo, m)
    return lo


x_eq = lambda t, x0=0.0: bisect(lambda x: K(t) - q(x, x0), x0, 1 - 1e-12)
fig = Svg(660, 420)
X, Y = lambda t: 62 + 1.6 * (t - 390), lambda x: 365 - 325 * x
fig.path([(62, 25), (62, 365), (632, 365)], INK, 1.6)
fig.text(14, 16, "conversion of SO_2 / %", 14, weight="bold", anchor="start")
for v in range(0, 101, 20):
    fig.line(57, Y(v / 100), 62, Y(v / 100))
    fig.text(53, Y(v / 100) + 5, str(v), 13, anchor="end")
for t in range(400, 741, 50):
    fig.line(X(t), 365, X(t), 370)
    fig.text(X(t), 386, str(t), 13)
fig.text(347, 409, "temperature / °C", 14)
ts = [390 + 355 * i / 70 for i in range(71)]
fig.path([(X(t), Y(x_eq(t))) for t in ts], INK, 2.4)
fig.text(X(652), Y(0.70), "equilibrium", 14, INK, "start")
x = 0.0
for bed in range(1, 5):
    x0 = x if bed == 4 else 0.0
    start = x
    end = start + 0.97 * (bisect(lambda z: x_eq(T_IN + RISE * (z - start), x0) - z, start, 1 - 1e-9) - start)
    t2 = T_IN + RISE * (end - start)
    c = GREEN if bed == 4 else RED
    if bed == 4:
        fig.path([(X(t), Y(x_eq(t, x0))) for t in ts], GREEN, 1.8, "6 4")
    fig.arrow(X(T_IN), Y(start), X(t2), Y(end), c, 2.4)
    print(bed, round(start, 4), round(end, 4), round(t2, 1), round(x_eq(t2, x0), 4))
    if bed < 3:
        fig.line(X(t2) - 3, Y(end), X(T_IN), Y(end), BLUE, 1.6, "2 4")
    if bed == 1:
        fig.text(X(505), Y(0.17), "bed 1: reaction heats the gas", 13, RED, "start")
        fig.text(X(500), Y(end) + 18, "cooling", 13, BLUE)
    if bed == 2:
        fig.text(X(490), Y(0.77), "bed 2", 13, RED, "start")
    x = end
fig.text(X(429), Y(0.925), "bed 3", 13, RED, "end")
fig.text(X(433), Y(1) - 8, "bed 4", 13, GREEN)
fig.text(X(745), Y(1) - 14, "equilibrium after SO_3 is absorbed", 13, GREEN, "end")
fig.save(__file__)
for t in (400, 430, 450, 500, 600, 700):
    print(t, round(K(t), 2), round(x_eq(t), 4))
