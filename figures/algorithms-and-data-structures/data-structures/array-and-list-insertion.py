"""Insertion of 31 in an array and in a linked list, with memory addresses (moves and links computed).
Used by algorithms-and-data-structures/data-structures/arrays-and-linked-lists."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, GREEN, PALE

d = Diagram(740, 480)
W, H, X, BASE = 70, 34, 170, 1000
old, new_value, at = [12, 25, 40, 57], 31, 2
new = old[:at] + [new_value] + old[at:]
d.text(20, 20, "Array", bold=True, size=15, anchor="start")
for y, label, vals in ((40, "before", old + [""]), (124, "after", new)):
    d.text(20, y + H / 2, label, anchor="start")
    fills = {i: PALE["ochre"] for i in range(at + 1, len(new))} if vals is new else {}
    if vals is new:
        fills[at] = PALE["green"]
    d.cells(X, y, vals, w=W, h=H, fills=fills)
for i in range(at, len(old)):
    d.line([(X + (i + .5) * W, 40 + H + 2), (X + (i + 1.5) * W, 122)], arrow=True)
for i in range(len(new)):
    d.text(X + (i + .5) * W, 124 + H + 14, BASE + 4 * i, size=12)
d.text(X + 5 * W + 24, 124 + H / 2, "2 values moved", size=13, anchor="start")

d.text(20, 214, "Linked list", bold=True, size=15, anchor="start")
addr = {12: 2064, 25: 2016, 40: 2112, 57: 2032, 31: 2080}
NW, STEP = 104, 142


def draw(y, vals, label, changed=(), fresh=None):
    d.text(20, y + H / 2, label, anchor="start")
    main = [v for v in vals if v != fresh]
    pos = {v: (X + i * STEP, y) for i, v in enumerate(main)}
    if fresh:
        pos[fresh] = (X + 1.5 * STEP, y + 92)
    for v, nxt in zip(vals, vals[1:] + [None]):
        x, yy = pos[v]
        d.box(x, yy, 44, H, v, fill=PALE["green"] if v == fresh else "#ffffff")
        d.box(x + 44, yy, NW - 44, H, addr[nxt] if nxt else "null", size=13,
              fill=PALE["green"] if v == fresh else PALE["ochre"] if v in changed else "#ffffff")
        d.text(x + 22, yy + H + 13, addr[v], size=12)
        if nxt is None:
            continue
        nx, ny = pos[nxt]
        if ny == yy:
            d.line([(x + NW, yy + H / 2), (nx - 1, ny + H / 2)], arrow=True)
        elif ny > yy:
            d.line([(x + 74, yy + H), (x + 74, ny + H / 2), (nx - 1, ny + H / 2)] if nx > x + 74 else
                   [(x + 88, yy + H), (nx + 22, ny - 1)], arrow=True)
        else:
            d.line([(x + NW, yy + H / 2), (nx + 74, yy + H / 2), (nx + 74, ny + H + 1)], arrow=True)


draw(236, old, "before")
draw(326, new, "after", changed=(25,), fresh=31)
d.text(X + 1.5 * STEP - 16, 418 + H / 2, "2 links set, no value moved", size=13, anchor="end")
d.save(__file__)
