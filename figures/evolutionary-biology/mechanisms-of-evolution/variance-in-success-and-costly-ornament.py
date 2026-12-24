"""Left: offspring of 10 males and 10 females in an invented population (same total, unequal spread).
Right: male fitness against ornament size, exp(b z - z^2 / 2k^2), for males in good and poor condition.

Used by content/evolutionary-biology/mechanisms-of-evolution/sexual-selection.md
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

MALES = [22, 10, 5, 3, 0, 0, 0, 0, 0, 0]
FEMALES = [5, 5, 4, 4, 4, 4, 4, 4, 3, 3]
assert sum(MALES) == sum(FEMALES) == 40
fig = Svg(660, 340)
fig.text(165, 22, "Offspring per individual", 15, weight="bold")
y = lambda n: 280 - n * 10
for n in (0, 5, 10, 15, 20):
    fig.line(40, y(n), 310, y(n), INK if n == 0 else "#d5cdbf", 1)
    fig.text(33, y(n) + 5, str(n), 13, anchor="end")
for i, (m, f) in enumerate(zip(MALES, FEMALES)):
    x0 = 46 + 26.5 * i
    if m:
        fig.rect(x0, y(m), 10, 10 * m, fill=BLUE, stroke=BLUE, width=1)
    fig.rect(x0 + 11, y(f), 10, 10 * f, fill="none", stroke=RED, width=1.6)
fig.rect(190, 136, 13, 13, fill=BLUE, stroke=BLUE)
fig.text(210, 148, "10 males", 13, anchor="start")
fig.rect(190, 159, 13, 13, stroke=RED)
fig.text(210, 171, "10 females", 13, anchor="start")
fig.text(175, 302, "individuals, most successful first", 13)

B = 0.2
X = lambda z: 390 + z * 25
Y = lambda w: 280 - w * 120
fig.text(515, 22, "Male fitness and ornament", 15, weight="bold")
fig.line(X(0), Y(0), X(10), Y(0), INK, 1.4)
fig.line(X(0), Y(0), X(0), Y(1.9), INK, 1.4)
for t in range(0, 11, 2):
    fig.line(X(t), Y(0), X(t), Y(0) + 5, INK, 1.2)
    fig.text(X(t), Y(0) + 20, str(t), 13)
for t in (0, 0.5, 1, 1.5):
    fig.line(X(0) - 5, Y(t), X(0), Y(t), INK, 1.2)
    fig.text(X(0) - 9, Y(t) + 5, f"{t:g}", 13, anchor="end")
for k, col, dash in ((5, BLUE, None), (3, RED, "6 4")):
    w = lambda z: exp(B * z - z * z / (2 * k * k))
    fig.path([(X(i / 8), Y(w(i / 8))) for i in range(81)], col, 2.4, dash)
    best = B * k * k
    fig.line(X(best), Y(w(best)), X(best), Y(0), col, 1.2, "2 4")
    fig.circle(X(best), Y(w(best)), 4.5, fill=col, stroke=col)
fig.text(X(5), Y(1.649) - 12, "good condition", 13, BLUE)
fig.text(X(2.1), Y(0.3), "poor", 13, RED, "start")
fig.text(X(2.1), Y(0.3) + 16, "condition", 13, RED, "start")
fig.text(515, 324, "ornament size z (cm)", 13)
fig.save(__file__)
