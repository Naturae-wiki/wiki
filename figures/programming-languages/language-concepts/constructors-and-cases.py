"""The expression (2 + 3) * 4 as constructors with evaluated results, and the case chosen by a
merge function for each pair of list constructors. Used by the page Algebraic data types and pattern matching."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(800, 330)
tree = ("Mul", ("Add", ("Num", 2), ("Num", 3)), ("Num", 4))


def ev(t):
    return t[1] if t[0] == "Num" else ev(t[1]) + ev(t[2]) if t[0] == "Add" else ev(t[1]) * ev(t[2])


def draw(t, x, y):
    leaf = t[0] == "Num"
    if not leaf:
        for sub, s in ((t[1], -1), (t[2], 1)):
            d.line([(x + 15 * s, y + 16), (x + 70 * s, y + 74)], arrow=True)
            draw(sub, x + 70 * s, y + 90)
    d.box(x - 36, y - 16, 72, 32, f"Num {t[1]}" if leaf else t[0], fill="#ffffff" if leaf else PALE["blue"], r=6)
    if leaf:
        d.text(x, y + 30, f"gives {ev(t)}", size=13, color=GREEN)
    else:
        d.text(x + 44, y, f"gives {ev(t)}", size=13, color=GREEN, anchor="start")


d.text(190, 20, "A value of type Expr", size=15, bold=True)
draw(tree, 210, 70)

# None stands for a pattern that accepts anything
cases = [("Nil", None), (None, "Nil"), ("Cons", "Cons")]
fills = [PALE["ochre"], PALE["green"], PALE["red"]]
d.text(600, 20, "Which case handles the pair?", size=15, bold=True)
d.text(610, 50, "second list", size=13, italic=True)
d.text(405, 74, "first list", size=13, italic=True)
for i, a in enumerate(("Nil", "Cons")):
    d.text(530 + 160 * i, 74, a, size=14, mono=True)
    d.text(440, 128 + 80 * i, a, size=14, mono=True, anchor="end")
    for j, b in enumerate(("Nil", "Cons")):
        fit = [k for k, (p, q) in enumerate(cases) if p in (None, a) and q in (None, b)]
        also = f"\n(case {fit[1] + 1} fits too)" if len(fit) > 1 else ""
        d.box(450 + 160 * j, 88 + 80 * i, 160, 80, f"case {fit[0] + 1}{also}", fill=fills[fit[0]], size=14)
for s, y in (("case 1:  (Nil, ys)", 268), ("case 2:  (xs, Nil)", 288), ("case 3:  (Cons(x, r), Cons(y, s))", 308)):
    d.text(450, y, s, size=13, mono=True, anchor="start")
d.save(__file__)
