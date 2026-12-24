"""Lotka-Volterra closed orbits, and prey against time with a type II response at two values of K.

Used by content/ecology/species-interactions/predator-prey-dynamics.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE


def rk4(f, y, h, n):
    out = [y]
    for _ in range(n):
        k1 = f(y)
        k2 = f([a + h / 2 * b for a, b in zip(y, k1)])
        k3 = f([a + h / 2 * b for a, b in zip(y, k2)])
        k4 = f([a + h * b for a, b in zip(y, k3)])
        y = [a + h / 6 * (p + 2 * q + 2 * s + t) for a, p, q, s, t in zip(y, k1, k2, k3, k4)]
        out.append(y)
    return out


R, A, E, M, H = 0.8, 0.04, 0.1, 0.4, 0.1


def lv(y):
    n, p = y
    return [R * n - A * n * p, E * A * n * p - M * p]


def rm(K):
    def f(y):
        n, p = y
        g = A * n / (1 + A * H * n)
        return [R * n * (1 - n / K) - g * p, E * g * p - M * p]
    return f


def period(start):
    o = rk4(lv, start, 0.01, 2500)
    for i in range(300, 2500):
        if o[i][1] < 20 <= o[i + 1][1]:
            return i + 1, o[:i + 2]


def main():
    fig = Svg(660, 330, font=13)
    # left: phase plane, N 0-250, P 0-50
    X = lambda n: 50 + n * 240 / 250
    Y = lambda p: 275 - p * 215 / 50
    fig.text(170, 22, "Lotka–Volterra: closed orbits", weight="bold")
    fig.line(50, 275, 295, 275); fig.line(50, 275, 50, 55)
    for v in (0, 100, 200):
        fig.line(X(v), 275, X(v), 279); fig.text(X(v), 293, str(v))
    for v in (20, 40):
        fig.line(46, Y(v), 50, Y(v)); fig.text(42, Y(v) + 4, str(v), anchor="end")
    fig.text(170, 314, "prey N"); fig.text(50, 46, "predators P", anchor="start")
    fig.line(X(100), 275, X(100), 60, OCHRE, 1.4, "5 4")
    fig.line(50, Y(20), 290, Y(20), GREEN, 1.4, "5 4")
    for n0, c, w in ((130, BLUE, 2), (200, RED, 2)):
        k, o = period([n0, 20])
        fig.path([(X(a), Y(b)) for a, b in o[::max(1, k // 80)]], c, w, close=True)
        fig._head(X(n0), Y(20) - 4, -1.5708, c, 10)
    fig.circle(X(100), Y(20), 4, fill=INK)
    fig.text(X(100) + 6, 70, "dP/dt = 0", color=OCHRE, anchor="start")
    fig.text(252, Y(20) + 17, "dN/dt = 0", color=GREEN, anchor="start")
    # right: prey against time
    U = lambda t: 375 + t * 265 / 120
    V = lambda n: 275 - n * 215 / 900
    fig.text(505, 22, "Prey limit K and type II response", weight="bold")
    fig.line(375, 275, 645, 275); fig.line(375, 275, 375, 55)
    for v in (0, 40, 80, 120):
        fig.line(U(v), 275, U(v), 279); fig.text(U(v), 293, str(v))
    for v in (300, 600, 900):
        fig.line(371, V(v), 375, V(v)); fig.text(367, V(v) + 4, str(v), anchor="end")
    fig.text(505, 314, "time (years)"); fig.text(375, 46, "prey N", anchor="start")
    for K, c, d in ((900, RED, None), (400, BLUE, "6 3")):
        o = rk4(rm(K), [200, 20], 0.02, 6000)
        fig.path([(U(i * .02), V(o[i][0])) for i in range(0, 6001, 50 if K == 900 else 75)], c, 2, d)
    fig.line(420, 42, 446, 42, RED, 2); fig.text(451, 46, "K = 900", color=RED, anchor="start")
    fig.line(530, 42, 556, 42, BLUE, 2, "6 3"); fig.text(561, 46, "K = 400", color=BLUE, anchor="start")
    fig.save(__file__)


if __name__ == "__main__":
    main()
