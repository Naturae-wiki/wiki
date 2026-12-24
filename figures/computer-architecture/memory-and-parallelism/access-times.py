"""Access times of the levels of the memory hierarchy as bars on a logarithmic axis.
Used by computer-architecture/memory-and-parallelism/memory-hierarchy."""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, GREY, PALE

LEVELS = [("L1 cache", 1.5, "1.5 ns", "blue"), ("L2 cache", 5, "5 ns", "blue"), ("L3 cache", 16, "16 ns", "blue"),
          ("main memory", 75, "75 ns", "ochre"), ("flash drive", 120e3, "120 µs", "red"),
          ("magnetic disc", 10e6, "10 ms", "red")]
TICKS = ["1 ns", "10 ns", "100 ns", "1 µs", "10 µs", "100 µs", "1 ms", "10 ms"]

d = Diagram(720, 310)
X0, W, BOTTOM = 130, 500, 250
d.axes(X0, BOTTOM, W, 230, [(i / 7, s) for i, s in enumerate(TICKS)], [], "access time, logarithmic scale")
for i in range(1, 8):
    d.line([(X0 + i * W / 7, 20), (X0 + i * W / 7, BOTTOM)], color="#d6d1ca", lw=1)
for i, (name, ns, label, tone) in enumerate(LEVELS):
    y, w = 28 + i * 37, log10(ns) / 7 * W
    d.text(X0 - 10, y + 12, name, size=13, anchor="end")
    d.box(X0, y, w, 24, fill=PALE[tone])
    d.box(X0 + w + 5, y + 2, 8.5 * len(label), 20, fill="#ffffff", stroke="none")
    d.text(X0 + w + 9, y + 12, label, size=13, anchor="start", bold=True)
d.save(__file__)
