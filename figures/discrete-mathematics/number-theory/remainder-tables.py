"""The numbers 0, 1, 2, ... placed by their remainders modulo (3, 5) and modulo (4, 6), computed.
Used by discrete-mathematics/number-theory/chinese-remainder-theorem."""
import sys
from math import lcm
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, PALE

d = Diagram(760, 270)
C, H = 44, 38
for x0, m, n, mark in [(70, 3, 5, 8), (440, 4, 6, None)]:
    y0 = 80
    L = lcm(m, n)
    d.text(x0 - 40, 18, f"{m} and {n}: {L} of {m * n} cells filled", anchor="start", bold=True)
    d.text(x0 + n * C / 2, 44, f"x mod {n}", italic=True)
    for j in range(n):
        d.text(x0 + (j + .5) * C, 66, j)
    d.text(x0 - 40, 66, f"x mod {m}", italic=True, anchor="middle" if m == 3 else "middle")
    for i in range(m):
        d.text(x0 - 18, y0 + (i + .5) * H, i)
    cell = {(x % m, x % n): x for x in range(L)}
    for i in range(m):
        for j in range(n):
            v = cell.get((i, j), "")
            d.box(x0 + j * C, y0 + i * H, C, H, v, fill="#ffffff" if v != "" else PALE["grey"])
    if mark is not None:
        i, j = mark % m, mark % n
        d.box(x0 + j * C, y0 + i * H, C, H, "", stroke=RED, lw=3.5)
d.save(__file__)
