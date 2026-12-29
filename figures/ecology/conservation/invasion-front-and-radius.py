"""Left: density against distance from the point of release at four times, from a numerical solution
of growth plus diffusion in the plane. Right: radius occupied against time, from the formula of the
page, with the line R = ct. Values: r = 0.5 per year, D = 10 km2 per year, N0 = 20, K = 5 per km2.
Used by ecology/conservation/invasive-species."""
from math import log, pi, sqrt
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

r, D, N0, K, Nc = 0.5, 10.0, 20, 5.0, 0.1
c = 2 * sqrt(r * D)

# explicit finite differences, radial symmetry, start from N0 animals near the centre
# (cell 0 has area pi dx^2 / 4, ring i has area 2 pi i dx^2)
n, dx, dt = 221, 1.0, 0.02
area = [pi * dx ** 2 / 4] + [2 * pi * i * dx ** 2 for i in range(1, n)]
N = [N0 / (area[0] + area[1]) if i < 2 else 0.0 for i in range(n)]
shots = {}
for step in range(1, 2001):
    new = N[:]
    new[0] = N[0] + dt * (4 * D * (N[1] - N[0]) / dx ** 2 + r * N[0] * (1 - N[0] / K))
    for i in range(1, n - 1):
        lap = (N[i + 1] - 2 * N[i] + N[i - 1]) / dx ** 2 + (N[i + 1] - N[i - 1]) / (2 * dx * i * dx)
        new[i] = N[i] + dt * (D * lap + r * N[i] * (1 - N[i] / K))
    N = new
    if step % 500 == 0:
        shots[step // 50] = N[:]

fig = Svg(660, 350)
X = lambda d: 50 + d * 270 / 200
Y = lambda v: 285 - 40 * v
fig.text(185, 22, "Density, seen from the release point", size=14, weight="bold")
fig.line(50, 70, 50, 285)
fig.line(50, 285, 325, 285)
for v in range(6):
    fig.line(45, Y(v), 50, Y(v))
    fig.text(41, Y(v) + 5, str(v), size=13, anchor="end")
for d in range(0, 201, 50):
    fig.line(X(d), 285, X(d), 290)
    fig.text(X(d), 304, str(d), size=13)
fig.text(185, 330, "distance (km)")
fig.text(14, 50, "animals per km^2", size=13, anchor="start")
for (t, prof), col, dash in zip(shots.items(), (BLUE, GREEN, OCHRE, RED), (None, "8 4", "3 3", "10 3 2 3")):
    fig.path([(X(i), Y(prof[i])) for i in range(0, 201, 3)], col, 2.3, dash=dash)
    half = next(i for i in range(n) if prof[i] < 1.9)
    fig.text(X(half) + 5 if half else X(24), Y(1.9 if half else 0.8), f"{t} yr", size=13, color=col, anchor="start")

X2 = lambda t: 400 + 6 * t
Y2 = lambda R: 285 - R * 215 / 200
fig.text(520, 22, "Radius of the occupied area", weight="bold")
fig.line(400, 70, 400, 285)
fig.line(400, 285, 642, 285)
for R in range(0, 201, 50):
    fig.line(395, Y2(R), 400, Y2(R))
    fig.text(391, Y2(R) + 5, str(R), size=13, anchor="end")
for t in range(0, 41, 10):
    fig.line(X2(t), 285, X2(t), 290)
    fig.text(X2(t), 304, str(t), size=13)
fig.text(520, 330, "time (years)")
fig.text(356, 50, "radius (km)", size=13, anchor="start")
fig.line(X2(0), Y2(0), X2(40), Y2(40 * c), BLUE, 1.8, dash="7 4")
rad = lambda t: sqrt(max(0, 4 * r * D * t * t - 4 * D * t * log(4 * pi * D * t * Nc / N0)))
fig.path([(X2(t), Y2(rad(t))) for t in [0.05] + [i / 2 for i in range(1, 81)]], RED, 2.5)
fig.text(X2(22), Y2(125), "R = ct", size=13, color=BLUE, anchor="end")
fig.text(X2(27), Y2(82), "exact formula", size=13, color=RED, anchor="start")
print({t: next(i for i in range(n) if p[i] < Nc) for t, p in shots.items()}, max(shots[40]))
fig.save(__file__)
