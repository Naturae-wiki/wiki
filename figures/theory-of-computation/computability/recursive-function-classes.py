"""Steps of the primitive recursion for 2 times 3, and the nested classes of recursive functions.
Used by theory-of-computation/computability/primitive-recursive-and-recursive-functions."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, PALE

d = Diagram(780, 330)
x, n = 2, 3
d.text(150, 20, f"{x} · {n} by primitive recursion", bold=True)
v = 0
for y in range(n + 1):
    top = 45 + y * 72
    d.box(60, top, 180, 36, f"{x} · {y} = {v}", fill=PALE["green" if y == n else "blue"], r=6)
    if y < n:
        d.line([(150, top + 36), (150, top + 72)], arrow=True)
        d.text(162, top + 53, f"add {x}", size=13, anchor="start")
        v += x
d.text(150, 316, "number of turns fixed at the start", size=13)
d.text(550, 20, "Classes of functions", bold=True)
d.box(330, 40, 440, 275, fill=PALE["ochre"], r=14)
d.box(350, 110, 400, 190, fill=PALE["blue"], r=14)
d.box(370, 180, 360, 105, fill=PALE["green"], r=14)
for y, a, b in [(58, "partial recursive (while loops)", "square root of x, defined for perfect squares only"),
                (128, "recursive (defined everywhere)", "Ackermann-Péter function, diagonal function d"),
                (202, "primitive recursive (for loops)", "sum, product, power, truncated subtraction,")]:
    d.text(550, y, a, bold=True)
    d.text(550, y + 26, b, size=13)
d.text(550, 248, "primality, Fibonacci numbers", size=13)
d.save(__file__)
