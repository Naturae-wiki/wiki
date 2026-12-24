"""Lomuto partition of eight values around the last one: regions after each comparison (computed).
Used by algorithms-and-data-structures/searching-and-sorting/quicksort."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

a = [7, 2, 9, 4, 3, 8, 1, 6]
n, p = len(a), a[-1]
d = Diagram(700, 440)
X, W, H, STEP = 130, 46, 30, 42


def row(r, i, j, label, note):
    y = 48 + r * STEP
    fills = {k: PALE["blue"] if k < i else PALE["red"] if k < j else "#ffffff" for k in range(n - 1)}
    fills[n - 1] = PALE["ochre"]
    if j == n:
        fills = {k: PALE["blue"] if k < i else PALE["ochre"] if k == i else PALE["red"] for k in range(n)}
    d.cells(X, y, a, w=W, h=H, fills=fills)
    if 0 < i:
        d.line([(X + i * W, y - 5), (X + i * W, y + H + 5)], lw=4)
    d.text(16, y + H / 2, label, size=13, anchor="start")
    d.text(X + n * W + 20, y + H / 2, note, size=13, anchor="start")


d.box(X, 12, 16, 16, fill=PALE["blue"])
d.text(X + 22, 20, "< 6", size=13, anchor="start")
d.box(X + 80, 12, 16, 16, fill=PALE["red"])
d.text(X + 102, 20, "≥ 6", size=13, anchor="start")
d.box(X + 160, 12, 16, 16, fill="#ffffff")
d.text(X + 182, 20, "not yet read", size=13, anchor="start")
d.box(X + 290, 12, 16, 16, fill=PALE["ochre"])
d.text(X + 312, 20, "pivot", size=13, anchor="start")
i = 0
row(0, 0, 0, "start", "i = 0")
for j in range(n - 1):
    v = a[j]
    if v < p:
        a[i], a[j] = a[j], a[i]
        i += 1
        note = f"swap, i = {i}"
    else:
        note = f"i = {i}"
    row(j + 1, i, j + 1, f"j = {j}: {v} {'<' if v < p else '≥'} 6", note)
a[i], a[-1] = a[-1], a[i]
row(n, i, n, "place pivot", f"6 at index {i}")
d.save(__file__)
