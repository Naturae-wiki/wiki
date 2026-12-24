"""Blocks of a Fenwick tree on 8 elements and the prefix query of length 7, for the page fenwick-and-segment-trees."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, PALE

a = [3, 1, 4, 1, 5, 9, 2, 6]
W, X0 = 70, 110
d = Diagram(700, 320)
low = lambda i: i & -i
used, i = set(), 7
while i:
    used.add(i)
    i -= low(i)
for i in range(1, 9):
    k = low(i)
    level = k.bit_length() - 1
    y = 165 - 44 * level
    s = sum(a[i - k:i])
    d.box(X0 + (i - k) * W + 3, y, k * W - 6, 32, f"T{i} = {s}", fill=PALE["ochre"] if i in used else "#ffffff",
          lw=2.5 if i in used else 1.2, bold=i in used, size=13)
for lv in range(4):
    d.text(X0 - 14, 181 - 44 * lv, f"length {2**lv}", size=13, anchor="end")
d.text(X0 - 14, 238, "array a", size=13, anchor="end")
d.cells(X0, 222, a, w=W, h=32)
d.text(X0 - 14, 272, "position", size=13, anchor="end")
d.text(X0 - 14, 294, "in binary", size=13, anchor="end")
for i in range(1, 9):
    d.text(X0 + (i - .5) * W, 272, i, size=13)
    d.text(X0 + (i - .5) * W, 294, f"{i:04b}", size=13, mono=True)
d.save(__file__)
