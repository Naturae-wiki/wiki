"""Share of error-free copies q^L of an RNA of length L for three copying accuracies q, and the level 1/s below
which a master sequence copied s = 4 times faster than its mutants is lost (Eigen's error threshold).

Used by content/evolutionary-biology/history-of-life/origin-of-life.md
"""
import sys
from math import log, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 390)
x = lambda n: 70 + 140 * log10(n)        # 1 to 10 000 nucleotides
y = lambda f: 320 - 260 * f
for n in (1, 10, 100, 1000, 10000):
    fig.line(x(n), y(1), x(n), y(0), "#d5cdbf", 1)
    fig.text(x(n), 340, f"{n:,}".replace(",", " "), 13)
for f in (0, 0.25, 0.5, 0.75, 1):
    fig.line(70, y(f), 630, y(f), "#d5cdbf" if f else INK, 1)
    fig.text(62, y(f) + 5, f"{f:g}", 13, anchor="end")
fig.line(70, y(0.25), 630, y(0.25), INK, 2, "2 5")
fig.text(78, y(0.25) - 8, "threshold for s = 4", 13, anchor="start")
fig.text(20, 30, "share of copies without errors", 13, anchor="start")
fig.text(350, 370, "length of the RNA (nucleotides)", 13)
for q, col, dash in ((0.95, RED, "3 4"), (0.99, BLUE, "9 4"), (0.999, INK, None)):
    fig.path([(x(10 ** (k / 20)), y(q ** (10 ** (k / 20)))) for k in range(81)], col, 2.4, dash)
    n = log(4) / -log(q)
    fig.circle(x(n), y(0.25), 5, col, col)
    fig.text(x(n) + 9, y(0.25) - 14, f"{n:.0f}" if n < 1000 else "1386", 13, col, "start")
    h = log(0.6) / log(q)
    fig.text(x(h) + 8, y(0.6) - 6, f"q = {q:g}", 13, col, "start", box=True)
fig.save(__file__)
