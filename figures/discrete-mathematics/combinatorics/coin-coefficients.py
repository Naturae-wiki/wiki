"""Coefficients of 1/(1-x), then times 1/(1-x^2), then times 1/(1-x^5), up to x^10 (computed).
Used by discrete-mathematics/combinatorics/counting-with-generating-functions."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))

from diagram import Diagram, INK, RED, BLUE, PALE

N, W, X0 = 10, 44, 190
d = Diagram(700, 330)
row = [1] + [0] * N
rows = []
for coin in (1, 2, 5):
    new = row[:]
    for n in range(coin, N + 1):
        new[n] += new[n - coin]
    rows.append(new)
    row = new
Y = [62, 140, 218]
for n in range(N + 1):
    d.text(X0 + (n + .5) * W, 40, n, size=13)
d.text(X0 - 14, 40, "amount n", size=13, anchor="end")
names = ["coins of 1", "coins of 1 and 2", "coins of 1, 2 and 5"]
for i, (y, r) in enumerate(zip(Y, rows)):
    fills = {1: {10: PALE["blue"]}, 2: {10: PALE["ochre"], 5: PALE["red"]}}.get(i, {})
    d.cells(X0, y, r, w=W, h=34, fills=fills, size=15)
    d.text(X0 - 14, y + 17, names[i], size=13, anchor="end")
cx = lambda n: X0 + (n + .5) * W
d.line([(cx(10), Y[1] + 34), (cx(10), Y[2])], color=BLUE, lw=2, arrow=True)
yb = Y[2] + 34
d.line([(cx(5), yb), (cx(5), yb + 24), (cx(10), yb + 24), (cx(10), yb)], color=RED, lw=2, arrow=True)
d.text((cx(5) + cx(10)) / 2, yb + 40, f"{rows[2][10]} = {rows[1][10]} (no coin of 5) + {rows[2][5]} (at least one coin of 5)", size=13)
d.save(__file__)
