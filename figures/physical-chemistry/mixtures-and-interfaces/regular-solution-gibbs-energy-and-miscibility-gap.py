"""Regular solution. Left: Gibbs energy of mixing over RT for beta = 0, 1, 2 and 2.5, with the common tangent.
Right: binodal and spinodal against T/T_c.

Used by content/physical-chemistry/mixtures-and-interfaces/regular-solutions.md
"""
import sys
from math import log, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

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
        fig.text(x0 - 9, px(0, y)[1] + 5, f"{y:g}".replace("-", "−"), 13, anchor="end")
    fig.text((x0 + x1) / 2, 377, xlab)
    fig.text((x0 + x1) / 2, 24, title, weight="bold")
    return px


def g(x, b):
    return (x * log(x) + (1 - x) * log(1 - x) if 0 < x < 1 else 0) + b * x * (1 - x)


def beta(x):
    """beta at which the mole fraction x lies on the binodal."""
    return log((1 - x) / x) / (1 - 2 * x)


fig = Svg(660, 392)
P = axes(fig, 52, 315, (-0.75, 0.05), (-0.6, -0.4, -0.2, 0), "mole fraction x", "Gibbs energy of mixing / RT")
xs = [0, 0.003, 0.008, 0.015, 0.025, 0.04] + [0.06 + 0.02 * i for i in range(45)] + [0.96, 0.975, 0.985, 0.992, 0.997, 1]
for b, color, dash, lab in ((0, GREEN, "2 4", -0.662), (1, OCHRE, "9 3 2 3", -0.416), (2, BLUE, "8 4", -0.167),
                            (2.5, RED, None, -0.04)):
    fig.path([P(x, g(x, b)) for x in xs], color, 2.3, dash)
    fig.text(*P(0.5, lab), f"β = {b}", 13, color, weight="bold")
lo, hi = 0.01, 0.49
for _ in range(60):
    m = (lo + hi) / 2
    lo, hi = (m, hi) if beta(m) > 2.5 else (lo, m)
print("binodal at 2.5:", lo, g(lo, 2.5))
a, z = P(lo, g(lo, 2.5)), P(1 - lo, g(lo, 2.5))
fig.line(*a, *z, INK, 1.4)
for q in (a, z):
    fig.circle(*q, 4.5, fill=INK)

Q = axes(fig, 382, 645, (0.4, 1.2), (0.4, 0.6, 0.8, 1, 1.2), "mole fraction x", "Miscibility gap, T / T_c")
half = [x for x in (0.0072 + 0.0143 * i for i in range(34)) if 2 / beta(x) >= 0.4]
bi = [(x, 2 / beta(x)) for x in half] + [(0.5, 1)] + [(1 - x, 2 / beta(x)) for x in reversed(half)]
fig.path([Q(*p) for p in bi], BLUE, 2.4)
sp = []
for i in range(51):
    x = 0.1127 + (1 - 2 * 0.1127) * i / 50
    sp.append(Q(x, 4 * x * (1 - x)))
fig.path(sp, RED, 2.2, "8 4")
fig.circle(*Q(0.5, 1), 5, fill=INK)
fig.text(*Q(0.5, 1.04), "critical point", 13)
fig.text(*Q(0.5, 1.13), "one phase", 14, weight="bold")
fig.text(*Q(0.5, 0.66), "unstable", 14, RED, weight="bold")
fig.text(*Q(0.5, 0.52), "two phases", 14, weight="bold")
fig.line(*Q(0.17, 0.975), *Q(0.25, 0.83), INK, 1.2)
fig.text(*Q(0.16, 0.99), "metastable", 13)
fig.save(__file__)
