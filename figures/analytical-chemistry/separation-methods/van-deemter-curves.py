"""Left: van Deemter curve H = A + B/u + C u and its three terms for 5 micrometre particles in a liquid
(A = 2 lambda d_p, B = 2 gamma D_m, C = omega d_p^2/D_m with lambda = 0.5, gamma = 0.7, omega = 0.1,
D_m = 1.0e-9 m2/s). Right: the same column model for particles of 10, 5 and 3 micrometres.
Used by analytical-chemistry/separation-methods/van-deemter-equation.
"""
import sys
from math import sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

fig = Svg(660, 340)
D = 1.0e-3  # mm2/s


def abc(d):  # d in mm; H in mm, u in mm/s
    return d, 1.4 * D, 0.1 * d * d / D


def axes(x0, hmax, step, title):
    X = lambda u: x0 + 62 * u
    Y = lambda h: 275 - 225 * h / hmax
    fig.line(X(0), Y(0), X(4), Y(0))
    fig.line(X(0), Y(0), X(0), Y(hmax))
    for u in range(5):
        fig.line(X(u), Y(0), X(u), Y(0) + 4)
        fig.text(X(u), Y(0) + 19, str(u), 13)
    for h in range(0, hmax + 1, step):
        fig.line(X(0) - 4, Y(h), X(0), Y(h))
        fig.text(X(0) - 8, Y(h) + 5, str(h), 13, anchor="end")
    fig.text(X(2), Y(0) + 42, "flow velocity u / (mm/s)", 13)
    fig.text(X(2), 24, title, weight="bold")
    fig.raw(f'<text transform="translate({x0 - 36},160) rotate(-90)" font-size="13" text-anchor="middle" '
            f'fill="{INK}">plate height H / µm</text>')
    return X, Y


def curve(X, Y, f, hmax, color, dash=None, width=2):
    us = [.03 * 1.0635 ** i for i in range(80)]
    pts = [(X(u), Y(1000 * f(u))) for u in us if u <= 4 and 1000 * f(u) <= hmax]
    fig.path(pts, color, width, dash)


X, Y = axes(58, 20, 5, "Three terms, 5 µm particles")
A, B, C = abc(.005)
curve(X, Y, lambda u: A + B / u + C * u, 20, INK, None, 2.6)
curve(X, Y, lambda u: A, 20, GREEN, "2 4")
curve(X, Y, lambda u: B / u, 20, BLUE, "8 4")
curve(X, Y, lambda u: C * u, 20, RED, "9 3 2 3")
uo, ho = sqrt(B / C), 1000 * (A + 2 * sqrt(B * C))
fig.circle(X(uo), Y(ho), 4, fill=INK)
fig.text(X(uo) + 6, Y(ho) - 16, "minimum", 13)
fig.text(X(2.6), Y(13.4), "H", 15)
fig.text(X(3.8), Y(5.4), "A", 15, GREEN)
fig.text(X(3.8), Y(1.0), "B/u", 15, BLUE)
fig.text(X(3.55), Y(9.9), "Cu", 15, RED)
X, Y = axes(388, 60, 20, "Effect of the particle size")
for d, c, dash, yl in ((10, RED, "9 3 2 3", 38), (5, INK, None, 20.5), (3, BLUE, "8 4", 9.5)):
    A2, B2, C2 = abc(d / 1000)
    curve(X, Y, lambda u: A2 + B2 / u + C2 * u, 60, c, dash)
    uo, ho = sqrt(B2 / C2), 1000 * (A2 + 2 * sqrt(B2 * C2))
    fig.circle(X(uo), Y(ho), 4, fill=c, stroke=c)
    fig.text(X(3.45), Y(yl if d != 10 else 52), f"{d} µm", 14, c)
fig.save(__file__)
