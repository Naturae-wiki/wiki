"""What the threads of one process share and what each has for itself.
Used by operating-systems/processes-and-scheduling/threads."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

d = Diagram(740, 300)
d.box(14, 34, 250, 250, fill="#faf8f5")
d.text(139, 18, "process with one thread", size=14, bold=True)
d.box(294, 34, 432, 250, fill="#faf8f5")
d.text(510, 18, "process with three threads", size=14, bold=True)
for x0, w, n in [(14, 250, 1), (294, 432, 3)]:
    d.text(x0 + 14, 52, "shared by all threads" if n > 1 else "memory and files", size=12, anchor="start")
    cell = (w - 28) / 4
    for i, s in enumerate(["code", "globals", "heap", "files"]):
        d.box(x0 + 14 + i * cell, 64, cell, 44, s, fill=PALE["blue"], size=13)
    d.text(x0 + 14, 132, "one set per thread" if n > 1 else "state of execution", size=12, anchor="start")
    step = (w - 28 + 14) / n
    for t in range(n):
        x, bw = x0 + 14 + t * step, step - 14
        d.box(x, 144, bw, 40, "registers, PC", fill=PALE["ochre"], size=13)
        d.box(x, 184, bw, 60, "stack", fill=PALE["red"], size=13)
        if n > 1:
            d.text(x + bw / 2, 264, f"thread {t + 1}", size=13, bold=True)
d.save(__file__)
