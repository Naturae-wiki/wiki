"""The same serial part seen by Amdahl (fixed work, shrinking time) and Gustafson (fixed time, growing work).
Used by computer-architecture/memory-and-parallelism/amdahl-law."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

S, UNIT, H = 0.2, 200, 12
d = Diagram(740, 400)
for x0, title, fixed_work in [(80, "Fixed work", True), (430, "Fixed time", False)]:
    d.text(x0, 20, title, size=14, bold=True, anchor="start")
    y = 40
    for n in (1, 2, 4, 8):
        length = (1 - S) / n if fixed_work else 1 - S
        work = S + n * length
        time = S + length
        d.text(x0 - 12, y + n * H / 2, f"N = {n}", size=13, anchor="end")
        d.box(x0, y, S * UNIT, H, fill=PALE["red"])
        for k in range(n):
            d.box(x0 + S * UNIT, y + k * H, length * UNIT, H, fill=PALE["blue"])
        d.text(x0 + time * UNIT + 10, y + n * H / 2, f"S = {work / time:.2f}", size=13, anchor="start")
        y += n * H + 18
    d.line([(x0, 300), (x0 + UNIT, 300)], arrow=True)
    d.text(x0 + UNIT / 2, 316, "time", size=13)
d.box(150, 350, 24, H, fill=PALE["red"])
d.text(182, 356, "serial part, one processor", size=13, anchor="start")
d.box(400, 350, 24, H, fill=PALE["blue"])
d.text(432, 356, "parallel part, one bar per processor", size=13, anchor="start")
d.save(__file__)
