"""Execution time of the array-sum loop in three versions, split into arithmetic, loads and branches.
Used by computer-architecture/processors/processor-performance."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

BASE, UNROLLED = (3001, 1000, 1000), (1 + 250 * 6, 1000, 250)      # arithmetic, loads, branches
VERSIONS = [("original", BASE, (1, 3, 2), 0.5), ("faster clock", BASE, (1, 4, 2), 0.4),
            ("unrolled loop", UNROLLED, (1, 3, 2), 0.5)]            # counts, cycles each, ns per cycle
KINDS = [("arithmetic", PALE["blue"]), ("loads", PALE["ochre"]), ("branches", PALE["green"])]

d = Diagram(760, 330)
X0, W = 150, 500
d.axes(X0, 270, W, 240, [(t / 4000, f"{t / 1000:.0f}") for t in range(0, 4001, 1000)], [], "time (µs)")
for i, (name, counts, cycles, tc) in enumerate(VERSIONS):
    y, x = 50 + i * 76, X0
    d.text(X0 - 12, y + 12, name, size=14, anchor="end", bold=True)
    d.text(X0 - 12, y + 31, f"{1 / tc:g} GHz", size=12, anchor="end")
    for (kind, fill), n, c in zip(KINDS, counts, cycles):
        w = n * c * tc / 4000 * W
        d.box(x, y, w, 42, fill=fill)
        if w > 70:
            d.text(x + w / 2, y + 13, kind, size=13)
            d.text(x + w / 2, y + 30, f"{n * c * tc / 1000:.2f} µs", size=12)
        else:
            d.text(x + w / 2, y + 21, f"{n * c * tc / 1000:.2f}", size=12)
        x += w
    total, N = sum(n * c for n, c in zip(counts, cycles)), sum(counts)
    d.text(x + 10, y + 12, f"{total * tc / 1000:.2f} µs", size=14, anchor="start", bold=True)
    d.text(x + 10, y + 31, f"CPI {total / N:.2f}", size=12, anchor="start")
d.save(__file__)
