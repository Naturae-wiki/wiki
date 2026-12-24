"""Left: log odds of type A against type B over the generations for three relative fitnesses of B
(start p = 0.1). Right: young reared, n(1 - n/10), against clutch size, with the line without
trade-off. Used by evolutionary-biology/mechanisms-of-evolution/fitness-and-adaptation."""
import sys
from math import log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 330)
# left panel: ln(p/q) = ln(p0/q0) - t ln(w_B)
X = lambda t: 62 + 190 * t / 30
Y = lambda v: 270 - 210 * (v + 3) / 7
fig.text(160, 24, "Competition: slope = ln(1/w_B)", 14, weight="bold")
fig.line(62, 60, 62, 270)
fig.line(62, 270, 256, 270)
for t in (0, 10, 20, 30):
    fig.line(X(t), 270, X(t), 275)
    fig.text(X(t), 290, str(t), 13)
for v in (-2, 0, 2, 4):
    fig.line(57, Y(v), 62, Y(v))
    fig.text(52, Y(v) + 4, str(v).replace("-", "\u2212"), 13, anchor="end")
fig.text(157, 314, "generations", 13)
fig.text(14, 46, "ln(p/q)", 13, anchor="start")
start = log(0.1 / 0.9)
for w, col, dash, lab in ((5 / 6, RED, None, "0.833"), (0.95, BLUE, "8 4", "0.95"), (1.0, OCHRE, "2 4", "1")):
    end = start - 30 * log(w)
    fig.line(X(0), Y(start), X(30), Y(end), col, 2.4, dash)
    fig.text(X(30) + 7, Y(end) + 5, "w_B = " + lab, 13, col, "start")
# right panel: clutch size
U = lambda n: 398 + 230 * n / 10
V = lambda y: 270 - 210 * y / 5
fig.text(510, 24, "Trade-off: the best is intermediate", 14, weight="bold")
fig.line(398, 60, 398, 270)
fig.line(398, 270, 632, 270)
for n in range(0, 11, 2):
    fig.line(U(n), 270, U(n), 275)
    fig.text(U(n), 290, str(n), 13)
for y in range(0, 6):
    fig.line(393, V(y), 398, V(y))
    fig.text(388, V(y) + 4, str(y), 13, anchor="end")
fig.text(513, 314, "eggs in the clutch, n", 13)
fig.text(372, 46, "young reared", 13, anchor="start")
fig.line(U(0), V(0), U(5), V(5), INK, 1.6, "5 4")
fig.text(U(5) + 8, V(4.8), "if all survived", 13, anchor="start")
fig.path([(U(k / 6), V(k / 6 * (1 - k / 60))) for k in range(61)], GREEN, 2.4)
for n in range(1, 10):
    fig.circle(U(n), V(n * (1 - n / 10)), 4, GREEN if n == 5 else "#fbf8f2", GREEN)
fig.text(U(5) + 14, V(2.5) - 14, "best: n = 5", 13, GREEN, "start")
fig.save(__file__)
