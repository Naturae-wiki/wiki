"""Left: ranges of measured effective moments (Wikipedia, Magnetochemistry) for ions of the first d series
against the spin-only curve sqrt(n(n+2)). Right: effective moment of an iron(II) complex with spin crossover,
two-state model with Delta H = 12 kJ/mol and Delta S = 60 J/(mol K), hence T1/2 = 200 K.
Used by content/inorganic-chemistry/coordination-chemistry/magnetism-of-complexes.md"""
import sys
from math import exp, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 370)
Y = lambda m: 305 - 38 * m
X = lambda n: 60 + 48 * n
for x0, x1 in ((60, 345), (430, 645)):
    fig.line(x0, Y(0), x1, Y(0))
    fig.line(x0, Y(0), x0, Y(6.5))
    for m in range(7):
        fig.line(x0 - 5, Y(m), x0, Y(m))
        fig.text(x0 - 9, Y(m) + 5, str(m), 13, anchor="end")
for n in range(1, 6):
    fig.line(X(n), Y(0), X(n), Y(0) + 5)
    fig.text(X(n), Y(0) + 21, str(n), 13)
fig.text(202, 354, "number of unpaired electrons, n", 14)
fig.text(60, 24, "Effective moment / μ_B, measured ranges", 14, anchor="start", weight="bold")
fig.path([(X(i / 20), Y(sqrt(i / 20 * (i / 20 + 2)))) for i in range(0, 109)], INK, 1.6, "7 4")
fig.text(X(0.25), Y(3.3), "spin only", 14, INK, "start")
fig.line(X(1.25), Y(3.1), X(1.72), Y(2.62), INK, 1)
DATA = [("Ti^{3+}", 1, -7, 1.73, 1.73), ("Cu^{2+}", 1, 7, 1.70, 2.20), ("Ni^{2+}", 2, 0, 2.8, 3.5),
        ("Cr^{3+}", 3, -7, 3.70, 3.90), ("Co^{2+}", 3, 7, 4.3, 5.0), ("Fe^{2+}", 4, 0, 5.1, 5.7),
        ("Mn^{2+}", 5, -7, 5.65, 6.10), ("Fe^{3+}", 5, 7, 5.7, 6.0)]
LAB = {"Ti^{3+}": (-14, 2.05), "Cu^{2+}": (22, 1.2), "Ni^{2+}": (0, 2.2), "Cr^{3+}": (-8, 3.1), "Co^{2+}": (4, 5.2),
       "Fe^{2+}": (0, 5.9), "Mn^{2+}": (-20, 6.3), "Fe^{3+}": (14, 5.1)}
for s, n, d, a, b in DATA:
    c = RED if s in ("Co^{2+}", "Fe^{2+}") else BLUE
    x = X(n) + d
    fig.line(x, Y(a), x, Y(b), c, 7) if b > a else fig.circle(x, Y(a), 4, c, c)
    dx, m = LAB[s]
    fig.text(X(n) + dx, Y(m), s, 13, c)
U = lambda T: 430 + 215 * T / 400
for T in range(0, 401, 100):
    fig.line(U(T), Y(0), U(T), Y(0) + 5)
    fig.text(U(T), Y(0) + 21, str(T), 13)
fig.text(538, 354, "temperature / K", 14)
fig.text(430, 24, "Iron(II), spin crossover", 14, anchor="start", weight="bold")
fig.line(430, Y(4.899), 645, Y(4.899), INK, 1.3, "7 4")
fig.text(436, Y(4.899) - 8, "n = 4, high spin", 13, INK, "start")
x_hs = lambda T: 1 / (1 + exp((12000 / T - 60) / 8.314463))
fig.path([(U(T), Y(sqrt(24 * x_hs(T)))) for T in range(20, 401, 5)], RED, 2.4)
fig.text(436, Y(0) - 28, "n = 0,", 13, INK, "start")
fig.text(436, Y(0) - 11, "low spin", 13, INK, "start")
fig.circle(U(200), Y(sqrt(12)), 4.5, INK, INK)
fig.text(U(200) + 11, Y(sqrt(12)) + 9, "half and half", 13, INK, "start")
fig.save(__file__)
