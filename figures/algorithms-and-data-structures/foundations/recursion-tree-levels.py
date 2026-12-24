"""Work per level of the recursion tree of T(n) = a T(n/2) + n, T(1) = 1, n = 16, for a = 1, 2, 3 (computed).
Used by algorithms-and-data-structures/foundations/divide-and-conquer-and-the-master-theorem."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))

from diagram import Diagram, PALE

d = Diagram(720, 300)
n = 16
for i, (a, fill) in enumerate(((1, "blue"), (2, "ochre"), (3, "red"))):
    x = 100 + 215 * i
    d.text(x, 24, f"a = {a}", size=15, bold=True, anchor="start")
    total = 0
    for j in range(5):
        work = a ** j * (n // 2 ** j)
        total += work
        y = 48 + 40 * j
        d.box(x, y, work * 1.7, 26, fill=PALE[fill])
        d.text(x + work * 1.7 + 8, y + 13, work, size=13, anchor="start")
        if i == 0:
            d.text(x - 12, y + 13, f"size {n // 2 ** j}", size=13, anchor="end")
    d.text(x, 262, f"total {total}", size=14, anchor="start")
d.save(__file__)
