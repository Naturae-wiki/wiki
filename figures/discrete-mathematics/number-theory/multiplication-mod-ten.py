"""The maps x -> 3x and x -> 4x on the residues modulo 10 (computed).
Used by discrete-mathematics/number-theory/modular-arithmetic."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))

from diagram import Diagram, INK, BLUE, RED, PALE

d = Diagram(720, 420)
Y = lambda r: 66 + 35 * r
for a, x0 in ((3, 70), (4, 430)):
    x1 = x0 + 220
    image = {a * x % 10 for x in range(10)}
    for x in range(10):
        y = a * x % 10
        hit = y == 6 and a == 4
        d.edge((x0, Y(x)), (x1, Y(y)), r=14, arrow=True, color=RED if hit else INK, lw=2.4 if hit else 1.2)
    for r in range(10):
        d.node(x0, Y(r), r, r=14, size=13)
        d.node(x1, Y(r), r, r=14, size=13, fill=PALE["blue"] if r in image else "#ffffff")
    d.text(x0, 34, "x", size=14)
    d.text(x1, 34, f"{a}x mod 10", size=14)
    d.text((x0 + x1) / 2, 405, "every residue is reached once" if a == 3 else "5 residues reached, each twice", size=13)
d.save(__file__)
