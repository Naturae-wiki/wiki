"""Left: mole fraction of ammonia at equilibrium against temperature for N2 + 3 H2, ideal gases, three pressures.
Right: model of the fraction reached in a fixed contact time at 200 bar, relaxation to equilibrium with an
Arrhenius constant (120 kJ/mol) for two catalysts, the better one 20 times faster.

K(T) from dH = -91.8 kJ/mol and dS = -198.1 J/(mol K) at 298 K (Chemistry 2e m68865), corrected with a linear
difference of heat capacities (ideal-gas values, checked with vibrational frequencies) valid from 250 to 650 °C.
Used by inorganic-chemistry/industrial-inorganic-chemistry/ammonia-synthesis.
"""
import sys
from math import exp, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

R, T0 = 8.314462618, 298.15
A, B = -61.47, 0.05597  # heat capacity difference A + B T, J/(mol K)


def lnK(t):
    T = t + 273.15
    H = -91800 + A * (T - T0) + B * (T * T - T0 * T0) / 2
    S = -198.1 + A * log(T / T0) + B * (T - T0)
    return -(H - T * S) / (R * T)


def y_eq(t, p):
    c, lo, hi = exp(lnK(t)) * p * p * 27 / 256, 0.0, 1.0
    for _ in range(50):
        y = (lo + hi) / 2
        lo, hi = (y, hi) if y * y < c * (1 - y) ** 4 else (lo, y)
    return lo


if __name__ == "__main__":
    fig = Svg(660, 370)
    TS = [250 + 400 * i / 70 for i in range(71)]
    for x0, title, letter in ((55, "Ammonia at equilibrium", "a"), (385, "Ammonia after a fixed time", "b")):
        fig.text(x0 - 40, 22, f"{title} / %", 14, weight="bold", anchor="start")
        fig.path([(x0, 40), (x0, 305), (x0 + 252, 305)], INK, 1.6)
        for v in range(0, 101, 20):
            fig.line(x0 - 5, 305 - 2.6 * v, x0, 305 - 2.6 * v)
            fig.text(x0 - 9, 310 - 2.6 * v, str(v), 13, anchor="end")
        for t in range(300, 601, 100):
            fig.line(x0 + 0.62 * (t - 250), 305, x0 + 0.62 * (t - 250), 310)
            fig.text(x0 + 0.62 * (t - 250), 326, str(t), 13)
        fig.text(x0 + 126, 350, "temperature / °C", 14)
    X = lambda t, x0: x0 + 0.62 * (t - 250)
    Y = lambda y: 305 - 260 * y
    for p, c, dash, tl, yl, an in ((400, RED, None, 445, 0.42, "start"), (100, INK, "9 5", 342, 0.31, "end"),
                                   (10, BLUE, "2 4", 325, 0.16, "start")):
        fig.path([(X(t, 55), Y(y_eq(t, p))) for t in TS], c, 2.3, dash)
        fig.text(X(tl, 55), Y(yl), f"{p} bar", 13, c, an)
    fig.path([(X(t, 385), Y(y_eq(t, 200))) for t in TS], INK, 2, "9 5")
    fig.text(X(320, 385) + 10, Y(y_eq(320, 200)) - 6, "equilibrium, 200 bar", 13, INK, "start")
    k = lambda t, f: f * exp(-120e3 / R * (1 / (t + 273.15) - 1 / 723.15))
    for f, c, name, tl, yl in ((2.0, GREEN, "better catalyst", 256, 0.255), (0.1, RED, "poorer one", 520, 0.012)):
        pts = [(t, y_eq(t, 200) * (1 - exp(-k(t, f)))) for t in TS]
        fig.path([(X(t, 385), Y(y)) for t, y in pts], c, 2.6, None if c == GREEN else "5 4")
        tm, ym = max(pts, key=lambda q: q[1])
        fig.circle(X(tm, 385), Y(ym), 4.5, c, c)
        print(name, tm, ym)
        fig.text(X(tl, 385), Y(yl), name, 13, c, "start")
    fig.save(__file__)
