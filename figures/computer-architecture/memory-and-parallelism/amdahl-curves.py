"""Speed-up against number of processors by Amdahl's law for four serial fractions, with their limits.
Used by computer-architecture/memory-and-parallelism/amdahl-law."""
import sys
from math import log2
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, BLUE, GREEN, GREY, OCHRE, RED

d = Diagram(720, 400)
XMAX, YMAX = 12, 7                      # powers of two on the two axes
at = d.axes(70, 340, 480, 290, [(i / XMAX, 2 ** i) for i in range(0, XMAX + 1, 2)],
            [(i / YMAX, 2 ** i) for i in range(YMAX + 1)], "number of processors N (each step is a factor 4)",
            "speed-up S (each step is a factor 2)")
d.line([at(0, 0), at(6.7 / XMAX, 6.7 / YMAX)], color=GREY, dash="5 4")
d.text(*at(4.15 / XMAX, 5.85 / YMAX), "S = N", size=13)
for s, color, dash in [(0.01, BLUE, None), (0.05, GREEN, "9 3"), (0.10, OCHRE, "3 3"), (0.25, RED, None)]:
    points = [i / 8 for i in range(8 * XMAX + 1)]
    d.line([at(u / XMAX, log2(1 / (s + (1 - s) / 2 ** u)) / YMAX) for u in points], color=color, lw=2.5, dash=dash)
    x, y = at(1, log2(1 / s) / YMAX)
    d.line([(x - 6, y), (x + 10, y)], color=color, lw=1.5)
    d.text(x + 16, y, f"s = {s:.0%}, limit {1 / s:.0f}", size=13, anchor="start")
d.save(__file__)
