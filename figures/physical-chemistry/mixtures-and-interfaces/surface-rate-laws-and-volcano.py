"""Left: rate against the pressure of A for the Langmuir-Hinshelwood mechanism (K_B p_B = 1) and for the Eley-Rideal
mechanism, each divided by its largest value. Right: turnover frequency of a two-step model cycle at 500 K against
the Gibbs energy of adsorption (A + * -> A*, A* -> P + *; overall -60 kJ/mol, intrinsic barriers 100 kJ/mol,
barriers changing by half of the Gibbs energy of the step), with forward and reverse rates included.

Used by content/physical-chemistry/mixtures-and-interfaces/heterogeneous-catalysis.md
"""
import sys
from math import exp, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

Y0, Y1 = 335, 50
T, RT, KTH = 500, 8.314462618e-3 * 500, 1.380649e-23 * 500 / 6.62607015e-34


def axes(fig, x0, x1, xr, xt, yr, yt, xlab, title):
    def px(x, y):
        return x0 + (x1 - x0) * (x - xr[0]) / (xr[1] - xr[0]), Y0 + (Y1 - Y0) * (y - yr[0]) / (yr[1] - yr[0])
    fig.line(x0, Y0, x0, Y1)
    fig.line(x0, Y0, x1, Y0)
    for x in xt:
        a = px(x, 0)[0]
        fig.line(a, Y0, a, Y0 + 5)
        fig.text(a, Y0 + 20, f"{x:g}".replace("-", "−"), 13)
    for y in yt:
        b = px(0, y)[1]
        fig.line(x0 - 5, b, x0, b)
        fig.text(x0 - 9, b + 5, f"{y:g}".replace("-", "−"), 13, anchor="end")
    fig.text((x0 + x1) / 2, 377, xlab)
    fig.text((x0 + x1) / 2, 24, title, weight="bold")
    return px


def tof(g, dg=-60, g0=100):
    k = lambda b: KTH * exp(-b / RT)
    b1, b2 = g0 + g / 2, g0 + (dg - g) / 2
    k1, r1, k2, r2 = k(b1), k(b1 - g), k(b2), k(b2 - (dg - g))
    return (k1 * k2 - r1 * r2) / (k1 + r1 + k2 + r2), (k1 + r2) / (k1 + r1 + k2 + r2)


fig = Svg(660, 392)
P = axes(fig, 45, 315, (0, 12), range(0, 13, 2), (0, 1.1), (0, 0.25, 0.5, 0.75, 1), "K_A p_A", "Rate / largest rate")
xs = [12 * (i / 70) ** 1.7 for i in range(71)]
fig.path([P(a, a / (2 + a) ** 2 * 8) for a in xs], BLUE, 2.4)
fig.path([P(a, a / (1 + a)) for a in xs], RED, 2.3, "9 4")
fig.line(*P(2, 0), *P(2, 1), INK, 1.1, "2 4")
fig.text(*P(12, 0.98), "Eley–Rideal", 13, RED, "end", "bold")
fig.text(*P(11.5, 0.4), "Langmuir–Hinshelwood", 13, BLUE, "end", "bold")
fig.text(*P(2.3, 0.08), "maximum at 2", 13, anchor="start")

Q = axes(fig, 382, 645, (-140, 80), range(-120, 81, 40), (-3, 5), range(-3, 6), "Gibbs energy of adsorption / (kJ/mol)",
         "log_{10} of turnover frequency (s^{−1})")
fig.path([Q(g, log10(tof(g)[0])) for g in range(-140, 81, 3)], GREEN, 2.6)
fig.line(*Q(-30, -3), *Q(-30, log10(tof(-30)[0])), INK, 1.1, "2 4")
fig.text(*Q(-137, 3.4), "strong binding:", 13, anchor="start")
fig.text(*Q(-137, 2.95), "sites blocked", 13, anchor="start")
fig.text(*Q(79, 3.4), "weak binding:", 13, anchor="end")
fig.text(*Q(79, 2.95), "sites empty", 13, anchor="end")
for g in (-120, -90, -30, 0, 30, 60):
    print(g, *tof(g))
fig.save(__file__)
