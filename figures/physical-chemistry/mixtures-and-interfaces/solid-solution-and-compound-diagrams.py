"""Left: calculated Cu-Ni diagram, ideal liquid and ideal solid solution. Right: model system whose components form a
solid compound AB that melts congruently (ideal liquid of A and B, pure solids).

Melting points and enthalpies of fusion of Cu and Ni from the mendeleev package. Model system: A 370 K, 12 kJ/mol;
B 400 K, 14 kJ/mol; AB 380 K, 40 kJ per mole of AB.
Used by content/physical-chemistry/mixtures-and-interfaces/solid-liquid-phase-diagrams.md
"""
import sys
from math import exp, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

R = 8.314462618
Y0, Y1 = 335, 50


def axes(fig, x0, x1, yr, yt, xlab, title):
    def px(x, y):
        return x0 + (x1 - x0) * x, Y0 + (Y1 - Y0) * (y - yr[0]) / (yr[1] - yr[0])
    fig.rect(x0, Y1, x1 - x0, Y0 - Y1, width=1.4)
    for x in (0, 0.2, 0.4, 0.6, 0.8, 1):
        fig.line(px(x, 0)[0], Y0, px(x, 0)[0], Y0 + 5)
        fig.text(px(x, 0)[0], Y0 + 20, f"{x:g}", 13)
    for y in yt:
        fig.line(x0 - 5, px(0, y)[1], x0, px(0, y)[1])
        fig.text(x0 - 9, px(0, y)[1] + 5, str(y), 13, anchor="end")
    fig.text((x0 + x1) / 2, 377, xlab)
    fig.text((x0 + x1) / 2, 24, title, weight="bold")
    return px


def ratio(t, h, tm):
    """Mole fraction in the liquid over mole fraction in the solid."""
    return exp(-h / R * (1 / t - 1 / tm))


def lens(t):
    a, b = ratio(t, 13010, 1357.77), ratio(t, 17610, 1728.15)
    xs = (1 - a) / (b - a)
    return b * xs, xs  # liquid, solid mole fraction of Ni


fig = Svg(660, 392)
P = axes(fig, 52, 315, (1050, 1500), range(1100, 1501, 100), "mole fraction of nickel", "Copper–nickel, T / °C")
ts = [1357.77 + (1728.15 - 1357.77) * i / 50 for i in range(51)]
fig.path([P(lens(t)[0], t - 273.15) for t in ts], BLUE, 2.4)
fig.path([P(lens(t)[1], t - 273.15) for t in ts], RED, 2.4, "8 4")
lo, hi = 1360, 1727
for _ in range(60):
    m = (lo + hi) / 2
    lo, hi = (m, hi) if lens(m)[0] < 0.5 else (lo, m)
print("liquidus at 0.5:", lo - 273.15, lens(lo))
a, b = P(0.5, lo - 273.15), P(lens(lo)[1], lo - 273.15)
fig.line(*a, *b, INK, 1.6)
fig.circle(*a, 4, fill=INK)
fig.circle(*b, 4, fill=INK)
fig.text(a[0] - 8, a[1] - 5, "L", 13, anchor="end")
fig.text(b[0] + 8, b[1] + 12, "S", 13, anchor="start")
fig.text(*P(0.28, 1390), "liquid", 14, BLUE, weight="bold")
fig.text(*P(0.68, 1170), "solid solution", 14, RED, weight="bold")

Q = axes(fig, 382, 645, (300, 410), range(300, 401, 20), "mole fraction of B", "Compound AB, T / K")
A = lambda t: 1 - ratio(t, 12000, 370)
B = lambda t: ratio(t, 14000, 400)


def ab(t):
    """The two liquid compositions in equilibrium with solid AB: 4x(1-x) = exp[-(H/R)(1/T - 1/Tm)]."""
    d = sqrt(max(0, 1 - ratio(t, 40000, 380)))
    return (1 - d) / 2, (1 + d) / 2


def cross(f, g, lo, hi):
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (f(m) - g(m)) * (f(lo) - g(lo)) > 0 else (lo, m)
    return lo


T1 = cross(A, lambda t: ab(t)[0], 300, 369)
T2 = cross(B, lambda t: ab(t)[1], 300, 399)
print("eutectics", T1, A(T1), T2, B(T2))
rng = lambda a, b, n=30: [a + (b - a) * i / n for i in range(n + 1)]
fig.path([Q(A(t), t) for t in rng(370, T1)], BLUE, 2.4)
fig.path([Q(B(t), t) for t in rng(400, T2)], BLUE, 2.4)
dome = [380 - (380 - T1) * (i / 24) ** 2 for i in range(24, -1, -1)]
dome2 = [380 - (380 - T2) * (i / 24) ** 2 for i in range(25)]
fig.path([Q(ab(t)[0], t) for t in dome] + [Q(ab(t)[1], t) for t in dome2], BLUE, 2.4)
fig.line(*Q(0, T1), *Q(0.5, T1), RED, 2.2, "8 4")
fig.line(*Q(0.5, T2), *Q(1, T2), RED, 2.2, "8 4")
fig.line(*Q(0.5, 300), *Q(0.5, 380), INK, 2.6)
fig.circle(*Q(A(T1), T1), 4.5, fill=INK)
fig.circle(*Q(B(T2), T2), 4.5, fill=INK)
fig.text(*Q(A(T1), T1 - 9), "E_1", 14, weight="bold")
fig.text(*Q(B(T2) + 0.02, T2 - 9), "E_2", 14, weight="bold")
fig.text(*Q(0.35, 395), "liquid", 14, BLUE, weight="bold")
fig.text(*Q(0.25, 307), "A(s) + AB(s)", 13)
fig.text(*Q(0.75, 307), "AB(s) + B(s)", 13)
fig.save(__file__)
