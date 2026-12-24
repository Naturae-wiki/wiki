"""Cantor's numbering of pairs along diagonals, and the diagonal argument on six real numbers.
Used by content/discrete-mathematics/logic-and-proof/cardinality-and-countability.md"""
import math
from decimal import Decimal, getcontext
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

getcontext().prec = 30
d = Diagram(700, 370)
S, ox, oy, N = 44, 50, 76, 5
pi = lambda a, b: (a + b) * (a + b + 1) // 2 + b
assert pi(1, 2) == 8
d.text(ox + 2.5 * S, 16, "(a) position of the pair (a, b)", bold=True)
d.text(ox - 18, oy - 15, "a", italic=True, size=15)
d.text(ox + N * S + 14, oy - 15, "b", italic=True, size=15)
for a in range(N):
    d.text(ox - 18, oy + (a + .5) * S, a)
    d.text(ox + (a + .5) * S, oy - 15, a)
    for b in range(N):
        s = a + b
        hit = (a, b) == (1, 2)
        d.box(ox + b * S, oy + a * S, S, S, fill=PALE["blue"] if s % 2 == 0 else "#ffffff", stroke=INK if not hit else RED, lw=1)
        d.text(ox + (b + .3) * S, oy + (a + .7) * S - 13, pi(a, b), size=14, bold=hit)
for s in range(1, N):
    x0, y0 = ox + .32 * S, oy + (s + .86) * S
    x1, y1 = ox + (s + .8) * S, oy + .38 * S
    d.shapes.append(f'<path d="M{x0 + 6:.1f} {y0 - 6:.1f} L{x1:.1f} {y1:.1f}" stroke="{OCHRE}" stroke-width="1.5" fill="none"/>')
    d._head(x1, y1, math.atan2(y1 - y0 + 6, x1 - x0 - 6), OCHRE)
d.text(ox + 2.5 * S, 340, "each arrow is one diagonal, a + b fixed", size=13)

E_ = sum(Decimal(1) / math.factorial(k) for k in range(28))
PI = Decimal("3.14159265358979323846")
nums = [("1/3", Decimal(1) / 3), ("√2 − 1", Decimal(2).sqrt() - 1), ("π − 3", PI - 3), ("e − 2", E_ - 2),
        ("1/7", Decimal(1) / 7), ("φ − 1", (1 + Decimal(5).sqrt()) / 2 - 1)]
rows = [str(v)[2:8] for _, v in nums]
assert rows == ["333333", "414213", "141592", "718281", "142857", "618033"]
bx, by, w, h = 440, 50, 34, 34
d.text(bx + 70, 16, "(b) a number missing from the list", bold=True)
for i, ((name, _), r) in enumerate(zip(nums, rows)):
    d.text(bx - 34, by + (i + .5) * h, name, anchor="end")
    d.text(bx - 6, by + (i + .5) * h, "0.", anchor="end")
    d.cells(bx, by + i * h, r, w=w, h=h, fills={i: PALE["ochre"]}, size=15)
    d.box(bx + i * w, by + i * h, w, h, stroke=RED, lw=2.5)
    d.text(bx + 6 * w + 12, by + (i + .5) * h, "…", anchor="start")
y = ["4" if r[i] == "5" else "5" for i, r in enumerate(rows)]
assert "".join(y) == "555545"
ty = by + 6 * h + 34
d.text(bx - 34, ty + h / 2, "y", anchor="end", bold=True, size=16)
d.text(bx - 6, ty + h / 2, "0.", anchor="end")
d.cells(bx, ty, y, w=w, h=h, fills={i: PALE["green"] for i in range(6)}, size=15)
d.text(bx + 6 * w + 12, ty + h / 2, "…", anchor="start")
d.text(bx + 70, 340, "rule: 5 becomes 4, any other digit becomes 5", size=13)
d.save(__file__)
