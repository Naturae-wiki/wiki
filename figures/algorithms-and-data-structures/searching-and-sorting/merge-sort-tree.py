"""Merge sort on eight values: splitting downwards, merging upwards, comparisons counted by the merges.
Used by algorithms-and-data-structures/searching-and-sorting/merge-sort."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

A = [7, 2, 9, 4, 3, 8, 1, 6]
d = Diagram(740, 452)
W, H, X, GAP = 40, 30, 130, 12


def merge(l, r):
    out, i, j, c = [], 0, 0, 0
    while i < len(l) and j < len(r):
        c += 1
        if l[i] <= r[j]:
            out.append(l[i]); i += 1
        else:
            out.append(r[j]); j += 1
    return out + l[i:] + r[j:], c


def x_of(k, size):
    # left edge of block k at a level whose blocks have the given size, centred over its children
    total = 8 * W + 7 * 3 * GAP
    return X + total * (k + .5) * size / 8 - size * W / 2


def mid(k, size):
    return x_of(k, size) + size * W / 2


blocks, y, size = [A], 20, 8
while size >= 1:
    for k, b in enumerate(blocks):
        d.cells(x_of(k, size), y, b, w=W, h=H, fills={i: PALE["grey"] for i in range(size)})
        if size > 1:
            for c in (2 * k, 2 * k + 1):
                d.line([(mid(k, size), y + H), (mid(c, size // 2), y + 60 - 1)], arrow=True, color=GREY)
    if size > 1:
        blocks = [h for b in blocks for h in (b[:size // 2], b[size // 2:])]
        y += 60
    size //= 2
size = 1
while size < 8:
    y0, y, total, new = y, y + 60, 0, []
    for k in range(0, len(blocks), 2):
        m, c = merge(blocks[k], blocks[k + 1])
        new.append(m)
        total += c
        for q in (k, k + 1):
            d.line([(mid(q, size), y0 + H), (mid(k // 2, 2 * size), y - 1)], arrow=True, color=BLUE)
        d.cells(x_of(k // 2, 2 * size), y, m, w=W, h=H, fills={i: PALE["blue"] for i in range(2 * size)})
    blocks, size = new, 2 * size
    d.text(16, y + 6, "merge", size=14, bold=True, anchor="start")
    d.text(16, y + 24, f"{total} comparisons", size=12, anchor="start")
d.text(16, 80 + H / 2, "split", size=14, bold=True, anchor="start")
d.save(__file__)
