"""Right and left fold of [1, 2, 3] with subtraction from 0, as trees with computed values.
Used by the page Higher-order functions."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

xs, z = [1, 2, 3], 0
d = Diagram(760, 330)


def value(t):
    return t if isinstance(t, int) else value(t[0]) - value(t[1])


def draw(t, x, y, side):
    """side is +1 when the nesting goes to the right, -1 when it goes to the left"""
    if isinstance(t, int):
        d.box(x - 17, y - 15, 34, 30, t, fill=PALE["ochre"] if t == z else "#ffffff")
        return
    for sub, s in ((t[0], -1), (t[1], 1)):
        d.edge((x, y), (x + 55 * s, y + 65), r=17)
        draw(sub, x + 55 * s, y + 65, side)
    d.node(x, y, "−", r=17, fill=PALE["blue"], size=17)
    d.text(x + 26 * side, y - 4, f"= {value(t)}".replace("-", "−"), size=14, color=BLUE, bold=True,
           anchor="start" if side > 0 else "end")


right = z
for v in reversed(xs):
    right = (v, right)
left = z
for v in xs:
    left = (left, v)
d.text(190, 22, "foldr: 1 − (2 − (3 − 0))", size=15, bold=True)
d.text(570, 22, "foldl: ((0 − 1) − 2) − 3", size=15, bold=True)
draw(right, 120, 75, 1)
draw(left, 640, 75, -1)
d.text(380, 312, "shaded square: the starting value 0", size=13, color=GREY)
d.save(__file__)
