"""The passes of least significant digit radix sort on eight three-digit numbers, computed here.

Used by algorithms-and-data-structures/searching-and-sorting/counting-sort-and-radix-sort.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, BLUE, OCHRE, GREY, PALE

a = [482, 417, 285, 412, 87, 480, 217, 83]
states = [a]
for i in range(3):
    states.append(sorted(states[-1], key=lambda x: x // 10**i % 10))    # Python's sort is stable

W, H, STEP, TOP, W3 = 26, 28, 36, 62, 78
X = [24 + i * 178 for i in range(4)]
d = Diagram(X[3] + W3 + 24, TOP + 8 * STEP + 8)
for c, (st, title) in enumerate(zip(states, ["input", "by units", "by tens", "by hundreds"])):
    d.text(X[c] + W3 / 2, 24, title, size=15, bold=True)
    for r, x in enumerate(st):
        y = TOP + r * STEP
        for j, ch in enumerate(f"{x:03d}"):
            on = c > 0 and j == 3 - c
            d.box(X[c] + j * W, y - 14, W, H, ch, fill=PALE["ochre"] if on else "#ffffff",
                  size=16, bold=on)
        if c < 3:
            r2 = states[c + 1].index(x)
            d.line([(X[c] + W3 + 5, y), (X[c + 1] - 5, TOP + r2 * STEP)], color=BLUE, lw=1.4, arrow=True)
d.save(__file__)
