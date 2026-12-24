"""Timeline of one processor alternating between user and kernel mode: a system call by A, then a timer
interrupt after which B runs. Page operating-systems/processes-and-scheduling/operating-system-kernel."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, BLUE, PALE

d = Diagram(720, 300)
U, K, H = 70, 185, 44                  # top of the user row, top of the kernel row, height
segs = [("u", 90, "A computes", "blue"), ("k", 145, "check, then write", "red"), ("u", 115, "A continues", "blue"),
        ("k", 145, "save A, load B", "red"), ("u", 105, "B runs", "green")]
d.line([(0, 149), (720, 149)], dash="5 5")
x, ends = 100, []
for lane, w, s, c in segs:
    y = U if lane == "u" else K
    d.box(x, y, w, H, s, fill=PALE[c])
    x += w
    ends.append(x)
for i, x in enumerate(ends[:-1]):
    down = i % 2 == 0
    d.line([(x, U + H if down else K), (x, K if down else U + H)], color=RED if down else BLUE, lw=2, arrow=True)
d.text(8, U + H / 2, "user mode", anchor="start", bold=True)
d.text(8, K + H / 2, "kernel mode", anchor="start", bold=True)
for x, s, c in ((ends[0], "ecall", RED), (ends[1], "sret", BLUE), (ends[2], "timer interrupt", RED), (ends[3], "sret", BLUE)):
    d.text(x + 8, 132 if c == RED else 166, s, size=13, color=c, anchor="start")
d.line([(100, 262), (700, 262)], arrow=True)
d.text(400, 280, "time", size=13)
d.text(400, 30, "One processor: at any moment it is in exactly one of the two rows", size=14)
d.save(__file__)
