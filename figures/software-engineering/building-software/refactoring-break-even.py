"""Cumulative hours with and without a refactoring (a=5, b=3, R=12) and their crossing, computed.
Used by software-engineering/building-software/refactoring-and-technical-debt."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, BLUE, INK

a, b, R, N, TOP = 5, 3, 12, 12, 60
n0 = R / (a - b)
d = Diagram(700, 380)
at = d.axes(60, 325, 460, 280, [(n / N, n) for n in range(0, N + 1, 2)], [(h / TOP, h) for h in range(0, TOP + 1, 10)],
            "number of changes", "total hours")
d.line([at(0, 0), at(1, a * N / TOP)], color=RED, lw=2.5)
d.line([at(0, R / TOP), at(1, (R + b * N) / TOP)], color=BLUE, lw=2.5, dash="8 4")
x, y = at(n0 / N, a * n0 / TOP)
d.line([(x, y), (x, 325)], dash="3 4", lw=1)
d.node(x, y, r=5, fill=INK)
d.text(x + 14, y + 20, f"balance: {n0:.0f} changes, {a * n0:.0f} hours", size=13, anchor="start")
xe, ye = at(1, a * N / TOP)
d.text(xe + 10, ye, "as it is", color=RED, anchor="start")
d.text(xe + 10, ye + 18, f"{a} h per change", color=RED, anchor="start", size=13)
xe, ye = at(1, (R + b * N) / TOP)
d.text(xe + 10, ye, "refactored first", color=BLUE, anchor="start")
d.text(xe + 10, ye + 18, f"{R} h, then {b} h per change", color=BLUE, anchor="start", size=13)
d.save(__file__)
