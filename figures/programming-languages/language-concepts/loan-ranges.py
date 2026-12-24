"""Range of a shared loan in two orders of the same program, from creation to last use.
Used by content/programming-languages/language-concepts/ownership-and-memory-safety.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, PALE

LINES = {"new": "let mut v = vec![10, 20, 30];", "borrow": "let first = &v[0];",
         "push": "v.push(40);", "use": 'println!("{}", first);'}
d = Diagram(700, 400)
for k, order in enumerate((["new", "borrow", "push", "use"], ["new", "borrow", "use", "push"])):
    top = 20 + 195 * k
    a, b, p = order.index("borrow"), order.index("use"), order.index("push")
    bad = a < p < b
    d.text(20, top + 8, "Rejected: push inside the loan" if bad else "Accepted: push after the loan",
           bold=True, anchor="start", color=RED if bad else GREEN)
    d.text(430, top + 8, "loan held by first", size=13, color=BLUE)
    d.text(590, top + 8, "exclusive access", size=13, color=RED)
    y = lambda i: top + 44 + 32 * i
    for i, op in enumerate(order):
        d.box(20, y(i) - 14, 330, 28, fill=PALE["red"] if bad and i == p else "#ffffff", stroke=PALE["grey"])
        d.text(32, y(i), f"{i + 1}  {LINES[op]}", mono=True, anchor="start")
        d.line([(355, y(i)), (670, y(i))], color=PALE["grey"], lw=1, dash="3 4")
    d.box(418, y(a) - 12, 24, y(b) - y(a) + 24, fill=PALE["blue"], stroke=BLUE, r=5)
    x, c = 590, y(p)
    d.shapes.append(f'<path d="M{x} {c-10} L{x+10} {c} L{x} {c+10} L{x-10} {c} Z" fill="{RED}"/>')
d.save(__file__)
