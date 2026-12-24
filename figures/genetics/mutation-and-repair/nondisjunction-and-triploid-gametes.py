"""Gametes after nondisjunction in meiosis I or II, and the balanced gametes of a triploid.

Left: copies of one chromosome in the four products (schematic). Right: probability 2^(1-x) that
a triploid with x chromosomes per set makes a gamete with one or two complete sets.
Used by genetics/mutation-and-repair/aneuploidy-and-polyploidy.
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 380, font=13)
fig.text(170, 24, "Nondisjunction of one pair", 14, weight="bold")


def cell(x, y, r, chroms, bad=False):
    fig.circle(x, y, r, stroke=RED if bad else INK, width=2.4 if bad else 1.5)
    for i, (c, double) in enumerate(chroms):
        cx = x + (i - (len(chroms) - 1) / 2) * 15
        for dx in ((-2.5, 2.5) if double else (0,)):
            fig.line(cx + dx, y - 9, cx + dx, y + 9, c, 3.2, "3 5" if c == RED else None)


A, B = (BLUE, True), (RED, True)
a, b = (BLUE, False), (RED, False)
for y0, name, mid, end, lab, bad in (
        (50, "in meiosis I", ([A, B], []), ([a, b], [a, b], [], []), ("n+1", "n+1", "n−1", "n−1"), (0, "I")),
        (215, "in meiosis II", ([A], [B]), ([a, a], [], [b], [b]), ("n+1", "n−1", "n", "n"), (1, "II"))):
    fig.text(20, y0 + 5, name, anchor="start", weight="bold")
    cell(170, y0 + 18, 21, [A, B])
    for i, mx in enumerate((95, 245)):
        fig.arrow(170 + (-20 if i == 0 else 20), y0 + 30, mx + (20 if i == 0 else -20), y0 + 58)
        cell(mx, y0 + 70, 20, mid[i], bad=(bad[0] == 0))
        for j in (0, 1):
            k = 2 * i + j
            gx = mx + (-36 if j == 0 else 36)
            fig.arrow(mx + (-12 if j == 0 else 12), y0 + 88, gx, y0 + 103)
            cell(gx, y0 + 121, 17, end[k], bad=lab[k] != "n")
            fig.text(gx, y0 + 153, lab[k])

fig.text(505, 24, "Balanced gametes of a triploid", 14, weight="bold")
X = lambda x: 390 + 11 * x
Y = lambda p: 60 - log10(p) * 38
fig.line(X(0), 326, X(22), 326)
fig.line(X(0), 326, X(0), 56)
for x in range(0, 21, 5):
    fig.line(X(x), 326, X(x), 331)
    fig.text(X(x), 347, str(x))
for e in range(0, 8):
    fig.line(X(0) - 5, Y(10**-e), X(0), Y(10**-e))
    fig.text(X(0) - 9, Y(10**-e) + 5, "1" if e == 0 else f"10^{{−{e}}}", anchor="end")
for x in range(1, 22):
    fig.circle(X(x), Y(2.0**(1 - x)), 3, fill=BLUE, stroke=BLUE)
fig.circle(X(11), Y(2.0**-10), 7, stroke=RED, width=2)
fig.text(X(11) + 12, Y(2.0**-10) - 6, "x = 11: 0.001", color=RED, anchor="start")
fig.text(505, 368, "chromosomes per set, x")
fig.text(X(0) + 8, 52, "probability", anchor="start")
fig.save(__file__)
