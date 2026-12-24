"""The two executions in the proof of the CAP theorem: group 2 observes the same events in both.
Used by computer-networks/distributed-systems/cap-theorem."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, GREEN, GREY, PALE

d = Diagram(780, 400)
for x0, write, title in ((0, False, "1. nothing is written"), (390, True, "2. v1 is written first")):
    g1, g2, mid = x0 + 90, x0 + 290, x0 + 190
    d.text(mid, 18, title, size=15, bold=True)
    d.line([(g2, 42), (g2, 320)], color=PALE["blue"], lw=170)
    for x, s in ((g1, "group 1"), (g2, "group 2")):
        d.text(x, 58, s, size=14, bold=True)
        d.line([(x, 104), (x, 312)], color=GREY, arrow=True)
        d.box(x - 38, 74, 76, 28, "holds v0", fill="#ffffff", size=13)
    d.line([(mid, 42), (mid, 320)], color=RED, dash="6 5", lw=2)
    d.text(mid, 336, "partition", size=13, color=RED)
    if write:
        d.box(g1 - 48, 126, 96, 28, "write(v1)", fill="#ffffff", size=13)
        d.line([(g1 + 48, 148), (mid - 12, 176)], color=INK, arrow=True)
        d.text(mid - 7, 183, "×", size=20, color=RED, bold=True, anchor="middle")
        d.box(g1 - 48, 182, 96, 28, "answer: done", fill="#ffffff", size=13)
    d.box(g2 - 48, 226, 96, 28, "read", fill="#ffffff", size=13)
    d.box(g2 - 48, 272, 96, 28, "answer: v0", fill="#ffffff", size=13, bold=True)
    d.text(mid, 366, "wrong: v1 was already written" if write else "correct: v0 is the latest value",
           size=14, bold=True, color=RED if write else GREEN)
d.text(390, 390, "The shaded events are the same in both executions.", size=13)
d.save(__file__)
