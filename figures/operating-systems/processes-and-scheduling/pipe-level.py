"""Number of blocks in a pipe of capacity 4 when a fast writer (1 ms per block) feeds a slow reader (3 ms per block),
simulated for 12 blocks. Page operating-systems/processes-and-scheduling/interprocess-communication."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, RED, BLUE, GREY


def simulate(capacity, n=12, make=1, use=3):
    level, writes, reads, next_w, next_r, t, levels = 0, [], [], make, 0, 0, []
    while len(reads) < n:
        moved = True
        while moved:
            moved = False
            if next_r <= t and level > 0:
                level, next_r, moved = level - 1, t + use, True
                reads.append(t)
            if len(writes) < n and next_w <= t and level < capacity:
                level, next_w, moved = level + 1, t + make, True
                writes.append(t)
        levels.append(level)
        t += 1
    return writes, reads, levels


writes, reads, levels = simulate(4)
print(writes, reads, simulate(100)[0][-1], max(simulate(100)[2]))
d = Diagram(700, 300)
X0, Y0, U, V = 60, 190, 16.5, 30
m = d.axes(X0, Y0, 36 * U, 4.6 * V, [(t / 36, t) for t in range(0, 37, 4)], [(v / 4.6, v) for v in range(5)],
           xlabel="", ylabel="blocks in the pipe")
d.line([(X0, Y0 - 4 * V), (X0 + 36 * U, Y0 - 4 * V)], color=GREY, dash="5 4", lw=1.2)
d.text(X0 + 36 * U, Y0 - 4 * V - 10, "capacity", size=12, color=GREY, anchor="end")
pts = [(X0, Y0)]
for t, v in enumerate(levels):
    pts += [(X0 + t * U, pts[-1][1]), (X0 + t * U, Y0 - v * V)]
d.line(pts, color=BLUE, lw=2.5)
d.text(X0 + 36 * U, Y0 + 34, "time (ms)", size=13, anchor="end")
for y, name, ts, c in ((245, "puts", writes, BLUE), (272, "takes", reads, RED)):
    d.text(X0 - 12, y, name, size=13, anchor="end", color=c)
    d.line([(X0, y), (X0 + 36 * U, y)], color="#d8d3cb", lw=1)
    for t in ts:
        if name == "puts":
            d.box(X0 + t * U - 4, y - 5, 8, 10, fill=c, stroke=c, lw=1)
        else:
            d.node(X0 + t * U, y, r=5, stroke=c)
d.save(__file__)
