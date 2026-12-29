"""Hawk-dove game with V = 0.4 and C = 1.0. Left: mean payoff of each strategy against the frequency of hawks.
Right: replicator dynamics dp/dt = p(1-p)(V - Cp)/2 (Runge-Kutta), with a third run at C = 0.3 < V.

Used by content/evolutionary-biology/mechanisms-of-evolution/evolutionary-game-theory.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

V, C = 0.4, 1.0


def run(p, c, t_end=60, n=60, sub=20):
    f = lambda q: 0.5 * q * (1 - q) * (V - c * q)
    h, out = t_end / n / sub, [(0, p)]
    for i in range(1, n + 1):
        for _ in range(sub):
            a = f(p); b = f(p + h * a / 2); d = f(p + h * b / 2); e = f(p + h * d)
            p += h * (a + 2 * b + 2 * d + e) / 6
        out.append((i * t_end / n, p))
    return out


if __name__ == "__main__":
    fig = Svg(660, 340)
    fig.text(170, 22, "Mean payoff (C = 1.0)", 15, weight="bold")
    X, Y = (lambda p: 62 + 240 * p), (lambda w: 187 - 340 * w)
    fig.line(X(0), Y(-0.3), X(0), Y(0.42), INK, 1.4)
    fig.line(X(0), Y(0), X(1), Y(0), "#b9b0a2", 1)
    fig.line(X(0), Y(-0.3), X(1), Y(-0.3), INK, 1.4)
    for w in (-0.2, 0, 0.2, 0.4):
        fig.line(X(0) - 5, Y(w), X(0), Y(w), INK, 1.2)
        fig.text(X(0) - 9, Y(w) + 5, f"{w:g}".replace("-", "\u2212"), 13, anchor="end")
    for p in (0, 0.2, 0.4, 0.6, 0.8, 1):
        fig.line(X(p), Y(-0.3), X(p), Y(-0.3) + 5, INK, 1.2)
        fig.text(X(p), Y(-0.3) + 20, f"{p:g}", 13)
    hawk = lambda p: p * (V - C) / 2 + (1 - p) * V
    dove = lambda p: (1 - p) * V / 2
    fig.path([(X(0), Y(hawk(0))), (X(1), Y(hawk(1)))], RED, 2.4)
    fig.path([(X(0), Y(dove(0))), (X(1), Y(dove(1)))], BLUE, 2.4, "7 4")
    s = V / C
    fig.line(X(s), Y(dove(s)), X(s), Y(-0.3), INK, 1.2, "2 4")
    fig.circle(X(s), Y(dove(s)), 5, fill=INK)
    fig.text(X(0.13), Y(0.37), "hawk", 14, RED, "start")
    fig.text(X(0.76), Y(0.075), "dove", 14, BLUE, "start")
    fig.text(X(s) + 8, Y(-0.25), "p* = 0.4", 13, INK, "start")
    fig.text(X(0.5), 340 - 8, "frequency of hawks p", 13)

    fig.text(510, 22, "Frequency of hawks in time", 15, weight="bold")
    X, Y = (lambda t: 385 + 4.2 * t), (lambda p: 289 - 243 * p)
    fig.line(X(0), Y(0), X(60), Y(0), INK, 1.4)
    fig.line(X(0), Y(0), X(0), Y(1), INK, 1.4)
    for p in (0, 0.2, 0.4, 0.6, 0.8, 1):
        fig.line(X(0) - 5, Y(p), X(0), Y(p), INK, 1.2)
        fig.text(X(0) - 9, Y(p) + 5, f"{p:g}", 13, anchor="end")
    for t in (0, 20, 40, 60):
        fig.line(X(t), Y(0), X(t), Y(0) + 5, INK, 1.2)
    for t in (0, 20, 40, 60):
        fig.text(X(t), Y(0) + 20, str(t), 13)
    fig.line(X(0), Y(0.4), X(60), Y(0.4), INK, 1, "2 4")
    fig.path([(X(t), Y(p)) for t, p in run(0.95, C)], RED, 2.4)
    fig.path([(X(t), Y(p)) for t, p in run(0.05, C)], RED, 2.4)
    fig.path([(X(t), Y(p)) for t, p in run(0.05, 0.3)], GREEN, 2.4, "7 4")
    fig.text(X(41), Y(0.33), "C = 1.0", 13, RED, "start")
    fig.text(X(41), Y(0.70), "C = 0.3", 13, GREEN, "start")
    fig.text(X(30), 332, "time (seasons)", 13)
    fig.save(__file__)
