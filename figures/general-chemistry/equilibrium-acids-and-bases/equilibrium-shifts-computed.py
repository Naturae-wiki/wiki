"""Left: fraction of N2O4 dissociated against pressure at three temperatures (K = 0.15 at 25 C,
reaction enthalpy 57.2 kJ/mol). Right: equilibrium amount of NH3 when N2 is added to 1 mol N2 +
3 mol H2 at 400 C (Kc = 0.50), at constant pressure (100 bar) and at constant volume, ideal gases.
Used by content/general-chemistry/equilibrium-acids-and-bases/le-chateliers-principle.md"""
import sys
from math import exp, log, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

R = 8.314462618
fig = Svg(660, 370)


def axes(x0, w, xt, yt, X, Y, top, bot, xlab, title):
    fig.line(x0, top, x0, bot)
    fig.line(x0, bot, x0 + w, bot)
    for v in xt:
        fig.line(X(v), bot, X(v), bot + 5)
        fig.text(X(v), bot + 20, f"{v:g}", 13)
    for v in yt:
        fig.line(x0 - 5, Y(v), x0, Y(v))
        fig.text(x0 - 9, Y(v) + 5, f"{v:.1f}" if max(yt) <= 1 else f"{v:.2f}", 13, anchor="end")
    fig.text(x0 + w / 2, bot + 44, xlab, 14)
    fig.text(x0 - 34, 48, title, 14, anchor="start")


top, bot = 65, 305
# left panel
X = lambda p: 50 + p * 48
Y = lambda a: bot - a * 240
axes(50, 240, range(6), [0, 0.2, 0.4, 0.6, 0.8, 1.0], X, Y, top, bot, "Pressure / bar", "Fraction of N_2O_4 dissociated")
fig.text(16, 22, "A", 15, anchor="start", weight="bold")
for tc, c, dash in ((50, RED, "9 5"), (25, INK, None), (0, BLUE, "2 4")):
    k = 0.15 * exp(57200 / R * (1 / 298.15 - 1 / (tc + 273.15)))
    alpha = lambda p: sqrt(k / (k + 4 * p))
    ps = [5 * (i / 70) ** 2 for i in range(71)]
    fig.path([(X(p), Y(alpha(p))) for p in ps], c, 2.3, dash)
    fig.text(X(5) + 6, Y(alpha(5)) + (2 if tc == 25 else 5), f"{tc} °C", 14, c, "start")

# right panel
Kc = 0.50
RT = 0.08314462618 * 673.15
Kp = Kc / RT ** 2


def nh3(n, h, p=None, v=None):
    """Equilibrium amount of NH3 from n mol N2 and h mol H2, at pressure p (bar) or volume v (L)."""
    lo, hi = 1e-9, h / 3 - 1e-9
    for _ in range(80):
        x = (lo + hi) / 2
        q = (2 * x) ** 2 / ((n - x) * (h - 3 * x) ** 3)
        q = q * (n + h - 2 * x) ** 2 / p ** 2 / Kp if p else q * v ** 2 / Kc
        lo, hi = (x, hi) if q < 1 else (lo, x)
    return 2 * lo


v0 = (4 - nh3(1, 3, p=100)) * RT / 100
X2 = lambda n: 390 + n * 24
Y2 = lambda a: bot - (a - 0.7) * 240 / 0.7
axes(390, 240, range(0, 11, 2), [0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4], X2, Y2, top, bot, "N_2 added / mol", "Amount of NH_3 at equilibrium / mol")
fig.text(356, 22, "B", 15, anchor="start", weight="bold")
ns = [i / 7 for i in range(71)]
fig.path([(X2(n), Y2(nh3(1 + n, 3, p=100))) for n in ns], RED, 2.3)
fig.path([(X2(n), Y2(nh3(1 + n, 3, v=v0))) for n in ns], BLUE, 2.3, "9 5")
fig.text(X2(9.8), Y2(1.10), "constant volume", 14, BLUE, "end")
fig.text(X2(9.8), Y2(0.86), "constant pressure", 14, RED, "end")
fig.circle(X2(2), Y2(nh3(3, 3, p=100)), 4.5, fill=RED, stroke=RED)
fig.text(X2(2), Y2(0.80), "maximum:", 13, INK)
fig.text(X2(2), Y2(0.80) + 17, "half is N_2", 13, INK)
print(v0, nh3(1, 3, v=v0), nh3(3, 3, v=v0), nh3(11, 3, v=v0), nh3(11, 3, p=100))
fig.save(__file__)
