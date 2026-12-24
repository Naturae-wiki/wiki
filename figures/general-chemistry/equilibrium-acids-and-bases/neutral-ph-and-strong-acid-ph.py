"""Left: pH of neutral water against temperature, half of pKw (Kw table of Chemistry 2e, Appendix E;
its 15 C entry is left out because it lies off the smooth curve through the others).
Right: pH of a strong monoprotic acid and of a strong base against log c at 25 C, from the exact
charge balance, with the simple formulas dashed.
Used by content/general-chemistry/equilibrium-acids-and-bases/ph-and-autoionisation-of-water.md"""
import sys
from math import log10, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

KW = {0: 0.112, 5: 0.182, 10: 0.288, 20: 0.671, 25: 0.991, 30: 1.432, 35: 2.042, 40: 2.851,
      45: 3.917, 50: 5.297, 55: 7.080, 60: 9.311, 75: 19.95, 100: 56.23}  # in units of 1e-14
fig = Svg(660, 370)
top, bot = 65, 305
# left panel
X = lambda t: 56 + t * 2.24
Y = lambda q: bot - (q - 6) * 150
fig.line(56, top, 56, bot)
fig.line(56, bot, 280, bot)
for t in range(0, 101, 25):
    fig.line(X(t), bot, X(t), bot + 5)
    fig.text(X(t), bot + 20, str(t), 13)
for q in (6.0, 6.5, 7.0, 7.5):
    fig.line(51, Y(q), 56, Y(q))
    fig.text(47, Y(q) + 5, f"{q:.1f}", 13, anchor="end")
fig.text(168, bot + 44, "Temperature / °C", 14)
fig.text(16, 22, "A", 15, anchor="start", weight="bold")
fig.text(16, 48, "pH of neutral water", 14, anchor="start")
pts = [(X(t), Y((14 - log10(k)) / 2)) for t, k in KW.items()]
fig.path(pts, INK, 2)
for p in pts:
    fig.circle(*p, 3.4, fill=INK, stroke="none")
fig.line(56, Y(7), 280, Y(7), INK, 1, "3 4")
fig.text(210, Y(7) - 26, "basic", 15, BLUE)
fig.text(110, Y(6.35), "acidic", 15, RED)
# right panel
Kw = 1e-14
X2 = lambda lc: 372 + (lc + 10) * 28
Y2 = lambda ph: bot - ph * 240 / 14
fig.line(372, top, 372, bot)
fig.line(372, bot, 624, bot)
for lc in range(-10, 0, 3):
    fig.line(X2(lc), bot, X2(lc), bot + 5)
    fig.text(X2(lc), bot + 20, "10^{%s}" % str(lc).replace("-", "−"), 13)
for q in range(0, 15, 2):
    fig.line(367, Y2(q), 372, Y2(q))
    fig.text(363, Y2(q) + 5, str(q), 13, anchor="end")
fig.text(498, bot + 44, "Concentration / (mol/L)", 14)
fig.text(336, 22, "B", 15, anchor="start", weight="bold")
fig.text(336, 48, "pH at 25 °C", 14, anchor="start")
lcs = [-10 + 9 * i / 70 for i in range(71)]
h = lambda c: (c + sqrt(c * c + 4 * Kw)) / 2
fig.path([(X2(l), Y2(-log10(h(10 ** l)))) for l in lcs], RED, 2.4)
fig.path([(X2(l), Y2(14 + log10(h(10 ** l)))) for l in lcs], BLUE, 2.4)
fig.line(X2(-10), Y2(10), X2(-1), Y2(1), RED, 1.4, "5 5")
fig.line(X2(-10), Y2(4), X2(-1), Y2(13), BLUE, 1.4, "5 5")
fig.text(X2(-2.6), Y2(12.6), "strong base", 14, BLUE, "end")
fig.text(X2(-2.6), Y2(1.0), "strong acid", 14, RED, "end")
fig.text(X2(-9.8), Y2(10.6), "pH = −log c", 13, RED, "start")
fig.text(X2(-9.8), Y2(2.5), "pH = 14 + log c", 13, BLUE, "start")
fig.save(__file__)
