"""Heapsort of 5 3 8 1 9 2: the first removal drawn on the tree, and the array after each phase (computed).
Used by algorithms-and-data-structures/searching-and-sorting/heapsort."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, PALE

d = Diagram(720, 480)


def sift_down(a, i, n):
    while 2 * i + 1 < n:
        c = 2 * i + 1
        if c + 1 < n and a[c + 1] > a[c]:
            c += 1
        if a[c] <= a[i]:
            break
        a[i], a[c] = a[c], a[i]
        i = c


a = [5, 3, 8, 1, 9, 2]
rows = [("input", a[:], len(a), False)]
for i in range(len(a) // 2 - 1, -1, -1):
    sift_down(a, i, len(a))
rows.append(("max-heap built", a[:], len(a), True))
trees = [("1. the heap", a[:], 6)]
for end in range(len(a) - 1, 0, -1):
    top = a[0]
    a[0], a[end] = a[end], a[0]
    if end == 5:
        trees.append(("2. swap 9 with the last, 2", a[:], end))
    sift_down(a, 0, end)
    if end == 5:
        trees.append(("3. sift 2 down", a[:], end))
    rows.append((f"{top} removed", a[:], end, True))

POS = [(0, 0), (-50, 55), (50, 55), (-75, 110), (-25, 110), (25, 110)]
for k, (title, t, n) in enumerate(trees):
    cx = 125 + 235 * k
    d.text(cx, 18, title, size=14, bold=True)
    for i, (dx, dy) in enumerate(POS):
        p = (cx + dx, 55 + dy)
        if i:
            q = POS[(i - 1) // 2]
            d.edge((cx + q[0], 55 + q[1]), p, r=16, dash="3 4" if i >= n else None)
        if i < n:
            d.node(*p, t[i], r=16, fill=PALE["blue"])
        else:
            d.box(p[0] - 15, p[1] - 15, 30, 30, t[i], fill=PALE["ochre"])
for i in range(6):
    d.text(278 + 44 * i, 212, i, size=12)
for k, (name, t, n, heap) in enumerate(rows):
    y = 224 + 33 * k
    d.text(240, y + 14, name, size=13, anchor="end")
    fill = PALE["blue"] if heap else "#ffffff"
    d.cells(256, y, t[:n], w=44, h=28, fills={i: fill for i in range(n)})
    d.cells(266 + 44 * n, y, t[n:], w=44, h=28, fills={i: PALE["ochre"] for i in range(6 - n)})
d.text(545, 271, "all six in the heap", size=13, anchor="start")
d.text(545, 304, "left of the gap: heap", size=13, anchor="start")
d.text(545, 337, "right of the gap: sorted", size=13, anchor="start")
d.save(__file__)
