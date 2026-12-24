"""Fall-off of a unimolecular rate constant: Lindemann mechanism (one energised state) against the
Rice-Ramsperger-Kassel model (s = 10 oscillators, E0/RT = 40.6), both scaled to the pressure at which
k is half its high-pressure value. Left: log-log fall-off. Right: reciprocal plot.

Used by content/physical-chemistry/chemical-kinetics/unimolecular-reactions.md
"""
import sys
from math import exp, factorial, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

S, B = 10, 40.6015


def rrk(u):
    """k/k_inf = integral of x^(s-1) e^(-x)/(s-1)! / (1 + (x/(x+B))^(s-1)/u) dx, with u = Z[M]/A."""
    n, top = 2000, 60.0
    h = top / n
    tot = 0
    for i in range(1, n):
        x = i * h
        tot += (4 if i % 2 else 2) * x ** (S - 1) * exp(-x) / (1 + (x / (x + B)) ** (S - 1) / u)
    return tot * h / 3 / factorial(S - 1)


lo, hi = -12.0, 2.0          # bisection for the half-value point
for _ in range(50):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if rrk(10 ** mid) < 0.5 else (lo, mid)
U = 10 ** lo


def lind(r):
    return r / (1 + r)


if __name__ == "__main__":
    print("u_half", U)
    fig = Svg(660, 340)
    X, Y, W, H = 62, 270, 240, 210

    def p(a, b):             # log r in -4..4, log k/kinf in -4..0.4
        return X + W * (a + 4) / 8, Y - H * (b + 4) / 4.4

    fig.text(X + W / 2, 22, "Fall-off", 15, weight="bold")
    fig.line(X, Y, X + W + 4, Y)
    fig.line(X, Y, X, Y - H - 4)
    for a, t in ((-4, "10^{−4}"), (-2, "10^{−2}"), (0, "1"), (2, "10^2"), (4, "10^4")):
        fig.line(p(a, -4)[0], Y, p(a, -4)[0], Y + 5)
        fig.text(p(a, -4)[0], Y + 21, t, 13)
    for b, t in ((-4, "10^{−4}"), (-3, "10^{−3}"), (-2, "10^{−2}"), (-1, "10^{−1}"), (0, "1")):
        fig.line(X - 5, p(0, b)[1], X, p(0, b)[1])
        fig.text(X - 8, p(0, b)[1] + 5, t, 13, anchor="end")
    grid = [-4 + 8 * i / 60 for i in range(61)]
    fig.line(*p(-4, 0), *p(4, 0), INK, 1, "2 4")
    fig.path([p(a, log10(lind(10 ** a))) for a in grid], BLUE, 2.3, "8 4")
    fig.path([p(a, log10(rrk(U * 10 ** a))) for a in grid], RED, 2.6)
    fig.text(*p(-2.35, -0.38), "RRK, s = 10", 14, RED)
    fig.text(*p(-0.9, -2.75), "Lindemann", 14, BLUE, "start")
    fig.text(*p(2.2, 0.15), "first order", 13)
    fig.text(*p(-1.8, -3.6), "slope 1: second order", 13, anchor="start")
    fig.text(X + W / 2, Y + 45, "p / p_{1/2}", 14)
    fig.text(X + 4, 48, "k_{uni} / k_∞", 14, anchor="end")

    X2, W2 = 400, 235

    def q(a, b):             # 1/r in 0..10, kinf/k in 0..12
        return X2 + W2 * a / 10, Y - H * b / 11.5

    fig.text(X2 + W2 / 2, 22, "Reciprocal plot", 15, weight="bold")
    fig.line(X2, Y, X2 + W2 + 4, Y)
    fig.line(X2, Y, X2, Y - H - 4)
    for a in range(0, 11, 2):
        fig.line(q(a, 0)[0], Y, q(a, 0)[0], Y + 5)
        fig.text(q(a, 0)[0], Y + 21, str(a), 13)
        fig.line(X2 - 5, q(0, a)[1], X2, q(0, a)[1])
        fig.text(X2 - 8, q(0, a)[1] + 5, str(a), 13, anchor="end")
    fig.line(*q(0, 1), *q(10, 11), BLUE, 2.3, "8 4")
    pts = [0.02, 0.05, 0.1, 0.2, 0.35, 0.5] + [0.75 + 9.25 * i / 40 for i in range(41)]
    fig.path([q(0, 1)] + [q(a, 1 / rrk(U / a)) for a in pts], RED, 2.6)
    fig.text(*q(5.6, 7.6), "Lindemann", 14, BLUE, "end")
    fig.text(*q(7.2, 2.3), "RRK, s = 10", 14, RED)
    fig.text(X2 + W2 / 2, Y + 45, "p_{1/2} / p", 14)
    fig.text(X2 + 4, 48, "k_∞ / k_{uni}", 14, anchor="end")
    fig.save(__file__)
