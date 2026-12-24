"""Harbour seals counted in the Wadden Sea, 1974-2014, on a linear and on a logarithmic scale.

Points: five moult counts (Brasseur et al. 2018, CC BY 4.0, quoted in the text of the paper).
Lines: exponential growth computed here. Periods I and III join the two counts; period II runs
back from the 2001 count at the fitted 12.7 % a year.
Used by content/ecology/populations/exponential-population-growth.md
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

COUNTS = [(1974, 3571), (1987, 8670), (2001, 16738), (2003, 10285), (2014, 23722)]
SEGMENTS = [
    (1974, 1987, 3571, (8670 / 3571) ** (1 / 13), BLUE, None),
    (1989, 2001, 16738 / 1.127 ** 12, 1.127, RED, "7 4"),
    (2003, 2014, 10285, (23722 / 10285) ** (1 / 11), GREEN, "2 4"),
]
TOP, BOT, W = 60, 290, 240
fig = Svg(660, 350, font=13)


def panel(x0, title, yscale, ticks):
    X = lambda t: x0 + (t - 1972) / 44 * W
    fig.text(x0 + W / 2, 28, title, 14, weight="bold")
    for v in ticks:
        fig.line(x0, yscale(v), x0 + W, yscale(v), "#d8d0c0", 1)
        fig.text(x0 - 6, yscale(v) + 4.5, f"{v:,}", anchor="end")
    fig.line(x0, TOP - 8, x0, BOT)
    fig.line(x0, BOT, x0 + W, BOT)
    for t in (1980, 1990, 2000, 2010):
        fig.line(X(t), BOT, X(t), BOT + 5)
        fig.text(X(t), BOT + 20, str(t))
    fig.text(x0 + W / 2, BOT + 42, "year")
    for a, b, n0, lam, col, dash in SEGMENTS:
        n = 30
        fig.path([(X(a + (b - a) * k / n), yscale(n0 * lam ** ((b - a) * k / n))) for k in range(n + 1)],
                 col, 2.4, dash)
    for t, v in COUNTS:
        fig.circle(X(t), yscale(v), 4, fill=INK, stroke=INK)
    return X


lin = lambda v: BOT - v / 25000 * (BOT - TOP)
lg = lambda v: BOT - (log10(v) - log10(2500)) / (1) * (BOT - TOP)
X = panel(70, "Seals counted, linear scale", lin, [5000, 10000, 15000, 20000, 25000])
fig.text(X(1980), lin(7000), "I", 14, BLUE, weight="bold")
fig.text(X(1993.5), lin(10800), "II", 14, RED, weight="bold")
fig.text(X(2006), lin(17500), "III", 14, GREEN, weight="bold")
X = panel(400, "Logarithmic scale, growth per year", lg, [2500, 5000, 10000, 20000])
fig.text(X(1977.5), lg(6900), "I: 7.1%", 13, BLUE)
fig.text(X(1990.5), lg(16500), "II: 12.7%", 13, RED)
fig.text(X(2007.5), lg(8700), "III: 7.9%", 13, GREEN)
fig.save(__file__)
