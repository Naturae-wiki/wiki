"""Store buffering litmus test in time, without and with a fence.
Used by computer-architecture/memory-and-parallelism/memory-consistency-models."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(720, 400)
T = lambda t: 110 + t * 75          # one step of time


def panel(y, title, fence):
    d.text(20, y, title, anchor="start", bold=True)
    memory, reads = {"x": 0, "y": 0}, {}
    rt, drain = (5, 4) if fence else (2, 4)    # time of the reads, time the writes reach memory
    log = sorted([(drain, "w", "x", 0), (drain, "w", "y", 1), (rt, "r", "y", 0), (rt, "r", "x", 1)])
    for t, k, var, core in log:
        if k == "w":
            memory[var] = 1
        else:
            reads[core] = (var, memory[var])
    for core, var in ((0, "x"), (1, "y")):
        yy = y + 22 + core * 56
        d.text(98, yy + 17, f"core {core}", anchor="end")
        d.box(T(0), yy, 70, 34, f"{var} = 1", fill=PALE["blue"])
        d.box(T(1), yy, (drain - 1) * 75 - 5, 34, "" if not fence else "write in buffer, fence waits",
              fill=PALE["ochre"], stroke=OCHRE, dash="5 3", size=13)
        v, val = reads[core]
        bad = val == 0
        if not fence:
            d.text(T(1) + 32, yy + 17, "in buffer", size=12)
            d.text(T(3) + 32, yy + 17, "in buffer", size=12)
        d.box(T(rt), yy, 100 if fence else 70, 34, f"read {v}: {val}", fill=PALE["red"] if bad else PALE["green"],
              stroke=RED if bad else GREEN, bold=True, size=13)
    d.line([(T(drain) - 2, y + 12), (T(drain) - 2, y + 120)], color=INK)
    d.text(T(drain) - 2, y + 130, "both writes reach memory", size=13)
    d.text(700, y + 67, f"r0 = {reads[0][1]}, r1 = {reads[1][1]}", anchor="end", bold=True)


panel(20, "without fences", False)
panel(205, "with a fence between write and read", True)
d.line([(110, 368), (640, 368)], arrow=True)
d.text(375, 384, "time", size=13)
d.save(__file__)
