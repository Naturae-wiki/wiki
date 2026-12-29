"""Left: marginal value theorem, gain g(t) = 24(1 - exp(-t/40)) with tangents from travel times 20 s and 80 s.
Right: rate of intake against encounter rate with the better prey, for a specialist and a generalist
(prey 100 J in 10 s; 20 J in 5 s, met 0.1 times per second).

Used by content/zoology/animal-behaviour/optimal-foraging.md
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

G, T = 24, 40
g = lambda t: G * (1 - exp(-t / T))


def best(tau):
    """Root of exp(u) = 1 + u + tau/T by bisection; returns t* = uT."""
    a, b = 1e-9, 50
    for _ in range(100):
        m = (a + b) / 2
        a, b = (m, b) if exp(m) - 1 - m < tau / T else (a, m)
    return a * T


if __name__ == "__main__":
    fig = Svg(660, 340)
    fig.text(180, 22, "When to leave a patch", 15, weight="bold")
    X, Y = (lambda t: 145 + 1.3 * t), (lambda n: 289 - 9.6 * n)
    fig.line(X(-86), Y(0), X(140), Y(0), INK, 1.4)
    fig.line(X(0), Y(0), X(0), Y(25), INK, 1.4)
    for n in (6, 12, 18, 24):
        fig.line(X(0) - 5, Y(n), X(0), Y(n), INK, 1.2)
        fig.text(X(0) - 9, Y(n) + 5, str(n), 13, anchor="end", box=True)
    for t in (-80, -20, 0, 34, 60, 100):
        fig.line(X(t), Y(0), X(t), Y(0) + 5, INK, 1.2)
        fig.text(X(t), Y(0) + 20, str(abs(t)), 13)
    fig.path([(X(2 * i), Y(g(2 * i))) for i in range(71)], INK, 2.6)
    for tau, col, dash in ((20, RED, None), (80, BLUE, "7 4")):
        t = best(tau)
        r = g(t) / (tau + t)
        end = min(140, 23.6 / r - tau)
        fig.line(X(-tau), Y(0), X(end), Y(r * (tau + end)), col, 1.8, dash)
        fig.line(X(t), Y(g(t)), X(t), Y(0), col, 1.2, "2 4")
        fig.circle(X(t), Y(g(t)), 4.5, fill=col, stroke=col)
    fig.text(X(102), Y(16.6), "larvae", 13, INK, "start")
    fig.text(X(102), Y(16.6) + 16, "found g(t)", 13, INK, "start")
    fig.text(X(-43), 332, "travel time (s)", 13)
    fig.text(X(70), 332, "time in patch (s)", 13)

    fig.text(515, 22, "Take the poorer prey too?", 15, weight="bold")
    X, Y = (lambda l: 395 + 1600 * l), (lambda r: 289 - 38 * r)
    fig.line(X(0), Y(0), X(0.15), Y(0), INK, 1.4)
    fig.line(X(0), Y(0), X(0), Y(6.2), INK, 1.4)
    for r in range(0, 7, 2):
        fig.line(X(0) - 5, Y(r), X(0), Y(r), INK, 1.2)
        fig.text(X(0) - 9, Y(r) + 5, str(r), 13, anchor="end")
    for l in (0, 0.05, 0.1, 0.15):
        fig.line(X(l), Y(0), X(l), Y(0) + 5, INK, 1.2)
        fig.text(X(l), Y(0) + 20, f"{l:g}", 13)
    ls = [i * 0.0025 for i in range(61)]
    fig.path([(X(l), Y(100 * l / (1 + 10 * l))) for l in ls], GREEN, 2.4)
    fig.path([(X(l), Y((100 * l + 2) / (1.5 + 10 * l))) for l in ls], RED, 2.4, "7 4")
    fig.line(X(1 / 15), Y(4), X(1 / 15), Y(0), INK, 1.2, "2 4")
    fig.circle(X(1 / 15), Y(4), 4.5, fill=INK)
    fig.text(X(1 / 15) + 8, Y(0.5), "0.067", 13, INK, "start")
    fig.text(X(0.004), Y(2.9), "both", 14, RED, "start")
    fig.text(X(0.075), Y(5.5), "better prey only", 14, GREEN, "end")
    fig.text(X(0) + 8, Y(6.2) + 6, "intake (J/s)", 13, INK, "start")
    fig.text(515, 332, "better prey met per second", 13)
    fig.save(__file__)
