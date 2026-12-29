"""Photons needed per net CO2 against leaf temperature, for C3 leaves at three internal CO2 levels
and for a C4 leaf without leaks.

phi = 2 G/C, G = 42.75 ppm exp[(Ea/R)(1/298.15 - 1/T)], Ea = 37.83 kJ/mol.
C3: 3 + 3.5 phi ATP and 2 + 2 phi NADPH per carboxylation, 1 - phi/2 net CO2.
C4: 5 ATP and 2 NADPH per CO2. Linear flow: 8 photons give 2 NADPH and 18/7 ATP;
missing ATP from cyclic flow at 7/3 photons each.
Used by: content/botany/plant-physiology/c4-and-cam-photosynthesis.md
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE


def gamma(t):
    return 42.75 * exp(37830 / 8.314 * (1 / 298.15 - 1 / (t + 273.15)))


def photons(atp, nadph):
    return 4 * nadph + (atp - nadph * 9 / 7) * 7 / 3


def c3(t, c):
    phi = 2 * gamma(t) / c
    return photons(3 + 3.5 * phi, 2 + 2 * phi) / (1 - phi / 2)


C4 = photons(5, 2)


def crossing(c):
    lo, hi = -20, 80
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if c3(mid, c) < C4 else (lo, mid)
    return lo


if __name__ == "__main__":
    fig = Svg(660, 400, font=14)
    X, Y, W, H = 70, 40, 440, 290
    P = lambda t, n: (X + W * (t - 10) / 30, Y + H * (22 - n) / 14)
    fig.line(X, Y, X, Y + H)
    fig.line(X, Y + H, X + W, Y + H)
    for t in range(10, 41, 5):
        x, y = P(t, 8)
        fig.line(x, y, x, y + 5)
        fig.text(x, y + 21, str(t))
    for n in range(8, 23, 2):
        x, y = P(10, n)
        fig.line(x - 5, y, x, y)
        fig.text(x - 9, y + 5, str(n), anchor="end")
    fig.text(X + W / 2, Y + H + 46, "leaf temperature (°C)")
    fig.text(14, 22, "photons per net CO_2", anchor="start")
    for c, col, dash, w in ((180, RED, "2 5", 2.5), (280, OCHRE, None, 2.5), (560, BLUE, "9 5", 2.5)):
        pts = [(10 + 30 * i / 70, c3(10 + 30 * i / 70, c)) for i in range(71)]
        pts = [p for p in pts if p[1] <= 22]
        fig.path([P(*p) for p in pts], col, w, dash)
        x, y = P(*pts[-1])
        fig.text(x + 8, y + (14 if c == 180 else 5), f"C_3, {c} ppm", color=col, anchor="start")
        t = crossing(c)
        if 10 < t < 40:
            fig.circle(*P(t, C4), 4.5, fill=INK)
            fig.text(P(t, C4)[0], P(t, C4)[1] + 24, f"{t:.0f} °C")
    fig.path([P(10, C4), P(40, C4)], GREEN, 3)
    fig.text(P(40, C4)[0] + 8, P(40, C4)[1] + 5, "C_4", color=GREEN, anchor="start", weight="bold")
    fig.save(__file__)
