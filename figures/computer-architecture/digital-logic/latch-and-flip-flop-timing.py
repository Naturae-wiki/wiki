"""Simulated response of a D latch and of a master-slave D flip-flop to one clock and one data
signal. Used by flip-flops-and-registers."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY

END, STEPS = 12, 10
TOGGLES = [1, 2.8, 3.4, 5, 6.8]            # times at which D changes, starting from 0
time = [k / STEPS for k in range(END * STEPS)]
clock = [int(t % 4 >= 2) for t in time]
data = [sum(t >= u for u in TOGGLES) % 2 for t in time]
latch = master = slave = 0
ql, qf = [], []
for c, v in zip(clock, data):
    if c:
        latch, slave = v, master           # the master is closed, the slave open
    else:
        master = v
    ql.append(latch)
    qf.append(slave)

d = Diagram(720, 310)
X, U = 120, 48
for r, (name, s, col) in enumerate((("clock", clock, INK), ("D", data, INK), ("latch Q", ql, BLUE),
                                    ("flip-flop Q", qf, RED))):
    y = 58 + r * 62
    pts = [(X, y - 30 * s[0])]
    for k in range(1, len(s)):
        if s[k] != s[k - 1]:
            pts += [(X + time[k] * U, y - 30 * s[k - 1]), (X + time[k] * U, y - 30 * s[k])]
    pts.append((X + END * U, y - 30 * s[-1]))
    d.line(pts, color=col, lw=2.4)
    d.text(X - 14, y - 15, name, anchor="end", bold=True, color=col)
for t in range(0, END + 1, 2):
    d.line([(X + t * U, 262), (X + t * U, 267)])
    d.text(X + t * U, 278, t, size=12)
for t in (2, 6, 10):
    d.line([(X + t * U, 14), (X + t * U, 262)], color=GREY, lw=1, dash="2 3")
d.line([(X, 262), (X + END * U, 262)])
d.text(X + END * U / 2, 298, "time (clock period = 4)", size=13)
d.save(__file__)
