"""Brusselator with a = 1, b = 3, integrated with RK4. Left: scaled concentrations x and y against
scaled time. Right: phase plane; two different starts end on the same limit cycle, around the unstable
steady state (1, 3).

Used by content/physical-chemistry/chemical-kinetics/oscillating-reactions.md
"""
import sys
from math import hypot
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

A, B, DT = 1.0, 3.0, 0.002


def f(x, y):
    return A - (B + 1) * x + x * x * y, B * x - x * x * y


def run(x, y, t_end):
    out = [(0.0, x, y)]
    for n in range(int(t_end / DT)):
        k1 = f(x, y)
        k2 = f(x + DT / 2 * k1[0], y + DT / 2 * k1[1])
        k3 = f(x + DT / 2 * k2[0], y + DT / 2 * k2[1])
        k4 = f(x + DT * k3[0], y + DT * k3[1])
        x += DT / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        y += DT / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        out.append(((n + 1) * DT, x, y))
    return out


def thin(pts, step):
    """Keep points at least `step` pixels apart."""
    keep = [pts[0]]
    for q in pts:
        if hypot(q[0] - keep[-1][0], q[1] - keep[-1][1]) >= step:
            keep.append(q)
    return keep


fig = Svg(660, 335)
X, Y, W, H = 48, 270, 310, 215
fig.text(X + W / 2, 22, "Concentrations against time", 15, weight="bold")


def p(t, c):
    return X + W * t / 25, Y - H * c / 5


one = run(1.0, 1.0, 25)
fig.path(thin([p(t, y) for t, x, y in one], 6.5), BLUE, 2.2, "7 4")
fig.path(thin([p(t, x) for t, x, y in one], 5), RED, 2.4)
fig.line(X, Y, X + W + 4, Y)
fig.line(X, Y, X, Y - H - 4)
for t in range(0, 26, 5):
    fig.line(p(t, 0)[0], Y, p(t, 0)[0], Y + 5)
    fig.text(p(t, 0)[0], Y + 21, str(t), 13)
for c in range(0, 6):
    fig.line(X - 5, p(0, c)[1], X, p(0, c)[1])
    fig.text(X - 9, p(0, c)[1] + 5, str(c), 13, anchor="end")
fig.text(X + W / 2, Y + 45, "scaled time τ = k_4t", 13)
fig.text(*p(2.4, 3.6), "y", 16, BLUE, weight="bold")
fig.text(*p(8.2, 2.5), "x", 16, RED, weight="bold")

X2, W2 = 415, 225
fig.text(X2 + W2 / 2, 22, "Phase plane", 15, weight="bold")


def q(x, y):
    return X2 + W2 * x / 5, Y - H * y / 5


late = run(1.0, 1.0, 40)
cycle = [r for r in late if r[0] > 30][: int(7.157 / DT) + 2]
fig.path(thin([q(x, y) for t, x, y in cycle], 5), INK, 3)
fig.path(thin([q(x, y) for t, x, y in run(1.05, 2.9, 11.5)], 7), GREEN, 1.6, "6 3")
fig.path(thin([q(x, y) for t, x, y in run(4.5, 0.2, 4.4)], 5), RED, 1.6, "2 3")
fig.circle(*q(4.5, 0.2), 3.5, fill=RED, stroke=RED)
fig.circle(*q(1, 3), 4.5, fill="#fbf8f2", stroke=INK)
fig.line(X2, Y, X2 + W2 + 4, Y)
fig.line(X2, Y, X2, Y - H - 4)
for c in range(0, 6):
    fig.line(q(c, 0)[0], Y, q(c, 0)[0], Y + 5)
    fig.text(q(c, 0)[0], Y + 21, str(c), 13)
    if c:
        fig.line(X2 - 5, q(0, c)[1], X2, q(0, c)[1])
        fig.text(X2 - 9, q(0, c)[1] + 5, str(c), 13, anchor="end")
fig.text(X2 + W2 / 2, Y + 45, "x", 15)
fig.text(X2 + 10, 52, "y", 15)
fig.text(*q(2.9, 3.6), "limit cycle", 14, anchor="start")
fig.text(*q(4.95, 0.42), "start", 13, RED)
fig.save(__file__)
