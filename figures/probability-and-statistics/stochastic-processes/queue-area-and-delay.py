"""Left: number in system for four customers, area = total time. Right: mean time in system
against utilisation, exponential and constant service.
Used by probability-and-statistics/stochastic-processes/queueing-theory."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

arr, svc = [0, 1, 2, 6], [2, 3, 1, 1]
dep, free = [], 0
for a, s in zip(arr, svc):
    free = max(free, a) + s
    dep.append(free)
d = Diagram(760, 350)
at = d.axes(50, 280, 270, 210, [(i / 7, i) for i in range(8)], [(i / 3, i) for i in range(4)],
            "time in minutes", "customers present")
for t in range(7):
    here = [i for i in range(4) if arr[i] <= t < dep[i]]
    for level, i in enumerate(here):
        x, y = at(t / 7, (level + 1) / 3)
        d.box(x, y, 270 / 7, 70, "ABCD"[i], fill=[PALE["blue"], PALE["ochre"], PALE["green"], PALE["red"]][i], lw=1)
total = sum(b - a for a, b in zip(arr, dep))
d.text(185, 95, f"area = {' + '.join(str(b - a) for a, b in zip(arr, dep))} = {total}", size=13)
top = 20
at = d.axes(430, 280, 290, 210, [(i / 5, f"{i / 5:.1f}") for i in range(6)], [(v / top, v) for v in range(0, 21, 5)],
            "utilisation", "mean time in system / service time")
for c2, col, dash in ((1, RED, None), (0, BLUE, "7 4")):
    pts = []
    for i in range(0, 1000):
        r = i / 1000
        v = 1 + r / (1 - r) * (1 + c2) / 2
        if v <= top:
            pts.append(at(r, v / top))
    d.line(pts, color=col, lw=2.2, dash=dash)
d.text(*at(.70, .42), "exponential", color=RED, size=13)
d.text(*at(.85, .05), "constant", color=BLUE, size=13)
d.line([at(1, 0), at(1, 1)], lw=1, dash="2 4")
d.save(__file__)
