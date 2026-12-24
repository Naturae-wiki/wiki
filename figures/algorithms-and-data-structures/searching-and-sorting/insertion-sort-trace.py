"""Insertion sort on 5 2 4 6 1 3: the array after each round, with the moves counted by the algorithm.
Used by algorithms-and-data-structures/searching-and-sorting/elementary-sorting-algorithms."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

a = [5, 2, 4, 6, 1, 3]
d = Diagram(700, 372)
X, W, H, STEP = 130, 54, 32, 58
y = 34
d.text(16, y + H / 2, "start", anchor="start", bold=True)
d.cells(X, y, a, w=W, h=H, fills={0: PALE["blue"]})
d.text(X + 6 * W + 24, 16, "comparisons, moves", size=13, anchor="start")
C = M = 0
for i in range(1, len(a)):
    x, j, comps = a[i], i, 0
    while j > 0:
        comps += 1
        if a[j - 1] <= x:
            break
        a[j] = a[j - 1]
        j -= 1
    a[j] = x
    C, M = C + comps, M + i - j
    y0, y = y, y + STEP
    d.text(16, y + H / 2, f"insert {x}", anchor="start", bold=True)
    d.cells(X, y, a, w=W, h=H, fills={k: PALE["green"] if k == j else PALE["blue"] for k in range(i + 1)})
    d.line([(X + (i + .5) * W, y0 + H + 1), (X + (j + .5) * W, y - 2)], arrow=True, color=GREEN)
    d.text(X + 6 * W + 24, y + H / 2, f"{comps}, {i - j}", anchor="start")
d.text(X + 6 * W + 80, y + H / 2, f"total {C}, {M}", anchor="start", bold=True)
d.save(__file__)
