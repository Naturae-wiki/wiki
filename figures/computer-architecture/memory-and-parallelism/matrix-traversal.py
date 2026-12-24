"""Hits and misses when an 8 by 8 matrix stored by rows is read by rows and by columns, with blocks
of 4 elements and a fast memory of 4 blocks that discards the least recently used one.
Used by computer-architecture/memory-and-parallelism/memory-hierarchy."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, BLUE, INK, PALE

N, BLOCK, ROOM, S = 8, 4, 4, 32


def missed(order):
    fast, out = [], set()
    for i, j in order:
        b = (N * i + j) // BLOCK
        if b in fast:
            fast.remove(b)
        else:
            out.add((i, j))
            if len(fast) == ROOM:
                fast.pop(0)
        fast.append(b)
    return out


d = Diagram(660, 350)
ROWS = [(i, j) for i in range(N) for j in range(N)]
for x0, title, order in ((40, "by rows", ROWS), (364, "by columns", [(j, i) for i, j in ROWS])):
    miss = missed(order)
    y0 = 58
    d.text(x0 + 4 * S, 16, title, bold=True, size=15)
    for i, j in ROWS:
        m = (i, j) in miss
        d.box(x0 + j * S, y0 + i * S, S, S, "M" if m else "", fill=PALE["red"] if m else "#ffffff", lw=0.6, size=13,
              bold=True)
    for i in range(N):
        for k in range(N // BLOCK):
            d.box(x0 + k * BLOCK * S, y0 + i * S, BLOCK * S, S, lw=2.2)
    if title == "by rows":
        d.line([(x0, 44), (x0 + N * S, 44)], color=BLUE, lw=2, arrow=True)
        d.text(x0 + 4 * S, 33, "order of visit", size=12, color=BLUE)
    else:
        d.line([(x0 - 14, y0), (x0 - 14, y0 + N * S)], color=BLUE, lw=2, arrow=True)
        d.text(x0 + 4 * S, 40, "down each column in turn", size=12, color=BLUE)
    d.text(x0 + 4 * S, y0 + N * S + 20, f"{len(miss)} misses in {len(order)} accesses", size=14)
d.save(__file__)
