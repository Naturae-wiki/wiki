"""Reaction quotient of H2 + I2 = 2 HI against the change x, for the mixture of the worked example
(0.020, 0.010 and 0.050 mol/L; K = 50.0 at 400 C). The crossing with K is the equilibrium.
Used by content/general-chemistry/equilibrium-acids-and-bases/reaction-quotient-and-equilibrium-composition.md"""
import sys
from math import log10, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

H, I, P, K = 0.020, 0.010, 0.050, 50.0
Q = lambda x: (P + 2 * x) ** 2 / ((H - x) * (I - x))
a, b, c = 4 - K, 4 * P + K * (H + I), P * P - K * H * I
xeq = (-b + sqrt(b * b - 4 * a * c)) / (2 * a)  # the root inside the allowed range

fig = Svg(660, 370)
X = lambda x: 90 + (x + 0.025) * 520 / 0.035
Y = lambda q: 190 - 40 * log10(q)      # q from 1e-3 to 1e4
top, bot = Y(1e4), Y(1e-3)
fig.line(90, top, 90, bot)
for e in range(-3, 5):
    y = Y(10.0 ** e)
    fig.line(85, y, 90, y)
    fig.text(80, y + 5, "10^{%s}" % str(e).replace("-", "−") if e not in (0, 1) else str(10 ** e), 13, anchor="end")
fig.line(90, bot, 610, bot)
for k in range(-25, 11, 5):
    fig.line(X(k / 1000), bot, X(k / 1000), bot + 5)
    fig.text(X(k / 1000), bot + 21, f"{k / 1000:.3f}".replace("-", "−") if k else "0", 13)
fig.text(350, bot + 46, "Change x / (mol/L), positive toward HI", 14)
fig.text(90, top - 9, "Q", 15, italic=True)
xs = [-0.02495 + i * (0.00999 + 0.02495) / 90 for i in range(91)]
xs = [x for x in xs if 1e-3 <= Q(x) <= 1e4]
lo, hi = -0.025, 0.0
for _ in range(60):                     # start the curve exactly at Q = 1e-3
    m = (lo + hi) / 2
    lo, hi = (m, hi) if Q(m) < 1e-3 else (lo, m)
fig.path([(X(x), Y(Q(x))) for x in [hi] + xs], BLUE, 2.4)
fig.line(90, Y(K), 610, Y(K), RED, 1.6, "7 5")
fig.text(98, Y(K) - 8, "Q = K = 50", 14, RED, "start")
fig.circle(X(0), Y(Q(0)), 5, fill="#fbf8f2", stroke=INK, width=2)
fig.text(X(0) + 12, Y(Q(0)) + 14, "start, Q = 12.5", 14, INK, "start")
fig.circle(X(xeq), Y(K), 5.5, fill=INK)
fig.text(X(xeq) - 10, Y(K) - 24, "equilibrium", 14, INK, "end")
fig.text(X(xeq) - 10, Y(K) - 8, f"x = {xeq:.4f}", 14, INK, "end")
fig.arrow(X(-0.0175), Y(6), X(-0.0095), Y(6), GREEN)
fig.text(X(-0.0135), Y(6) - 9, "Q < K: forward", 14, GREEN)
fig.arrow(605, top + 3, X(xeq) + 12, top + 3, GREEN)
fig.text(X(xeq) + 4, top + 8, "Q > K: reverse", 14, GREEN, "end")
fig.save(__file__)
