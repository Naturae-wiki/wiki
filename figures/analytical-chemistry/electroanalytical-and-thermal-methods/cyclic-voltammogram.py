"""Left: cyclic voltammogram of a reversible one-electron oxidation at 25 °C with equal diffusion coefficients,
from the semi-integral of the current, m(t) = F A c sqrt(D) / (1 + exp(-F(E - E0')/RT)), solved step by step.
Right: peak current against the square root of the scan rate, disc 3.0 mm wide, D = 1.0e-9 m2/s.

Used by content/analytical-chemistry/electroanalytical-and-thermal-methods/voltammetry.md
"""
import sys
from math import exp, pi, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

F, RT = 96485.33212, 8.314462618 * 298.15
TURN, N = 0.300 * F / RT, 700                      # half sweep in units of RT/F, steps per half sweep
h = 2 * TURN / N
w = [sqrt(k + 1) - sqrt(k) for k in range(2 * N)]
theta, chi = [], []
for n in range(1, 2 * N + 1):
    t = -TURN + n * h if n <= N else TURN - (n - N) * h
    m = sqrt(pi) / (2 * sqrt(h) * (1 + exp(-t)))
    chi.append(m - sum(chi[j] * w[n - 1 - j] for j in range(n - 1)))
    theta.append(t)
top = max(chi)

fig = Svg(660, 350, 13)
X, W, Y = 52, 270, 165


def p(e, i):
    return X + W * (e + 300) / 600, Y - 115 * i


fig.line(X, 40, X, 290)
fig.line(X, 290, X + W, 290)
fig.line(X, Y, X + W, Y, "#9b9488", 1)
fig.line(p(0, 0)[0], 40, p(0, 0)[0], 290, "#9b9488", 1, "3 4")
for e in range(-300, 301, 100):
    x = p(e, 0)[0]
    fig.line(x, 290, x, 295)
    fig.text(x, 311, str(e).replace("-", "−"), 13)
for i in (-1, 0, 1):
    fig.line(X - 5, p(0, i)[1], X, p(0, i)[1])
    fig.text(X - 8, p(0, i)[1] + 5, str(i).replace("-", "−"), 13, anchor="end")
fig.text(X + W / 2, 335, "(E − E°′) / mV", 13)
fig.text(12, 24, "I / I_p", 13, anchor="start")
pts = [p(a * RT / F * 1000, c / top) for a, c in zip(theta, chi)]
fig.path(pts[:N:12] + [pts[N - 1]], BLUE, 2.2)
fig.path(pts[N - 1::12] + [pts[-1]], RED, 2.2, "7 4")
fig.text(p(65, 0)[0], 38, "R → O + e^−", 13, BLUE, "start")
fig.text(p(-65, 0)[0], 272, "O + e^− → R", 13, RED, "end")
fig.arrow(p(-250, 0)[0], Y - 14, p(-140, 0)[0], Y - 14, BLUE)
fig.arrow(p(270, 0)[0], Y + 40, p(160, 0)[0], Y + 40, RED)

# peak current
A, D = pi * 0.0015 ** 2, 1e-9
X2, W2 = 415, 220
fig.line(X2, 40, X2, 290)
fig.line(X2, 290, X2 + W2, 290)
for v in (0, 0.2, 0.4, 0.6):
    x = X2 + W2 * v / 0.7
    fig.line(x, 290, x, 295)
    fig.text(x, 311, str(v), 13)
for i in (0, 20, 40, 60, 80):
    y = 290 - 250 * i / 90
    fig.line(X2 - 5, y, X2, y)
    fig.text(X2 - 8, y + 5, str(i), 13, anchor="end")
fig.text(X2 - 30, 24, "I_p / μA", 13, anchor="start")
fig.text(X2 + W2 / 2, 335, "square root of v / (V/s)", 13)
for c, col, dash in ((1, INK, None), (2, BLUE, "7 4")):
    q = [(X2 + W2 * r / 0.7, 290 - 250 / 90 * 1e6 * top * F * A * c * sqrt(F * D / RT) * r) for r in (0, 0.65)]
    fig.path(q, col, 2.2, dash)
    for v in (0.02, 0.05, 0.1, 0.2, 0.4):
        r = sqrt(v)
        fig.circle(X2 + W2 * r / 0.7, 290 - 250 / 90 * 1e6 * top * F * A * c * sqrt(F * D / RT) * r, 3.5, col, col)
fig.text(X2 + 120, 118, "2 mmol/L", 13, BLUE, "end")
fig.text(X2 + 145, 262, "1 mmol/L", 13, INK, "start")
fig.save(__file__)
