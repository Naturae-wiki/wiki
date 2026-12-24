"""Left: contents of the stack while the bracket checker reads "([]{})". Right: states of a ring
buffer with 5 slots under the page's sequence of operations. Both are simulated here.
Used by algorithms-and-data-structures/data-structures/stacks-and-queues."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(720, 372)
d.text(20, 20, "(a) Stack while reading ( [ ] { } )", anchor="start", bold=True)
s, stack = "([]{})", []
for i, ch in enumerate(s):
    if ch in "([{":
        stack.append(ch)
    else:
        stack.pop()
    x = 24 + 46 * i
    d.line([(x, 90), (x, 200), (x + 36, 200), (x + 36, 90)])
    for k, e in enumerate(stack):
        d.box(x + 3, 166 - 34 * k, 30, 30, e, fill=PALE["ochre"] if k == len(stack) - 1 else PALE["blue"])
    d.text(x + 18, 222, "read " + ch if i == 0 else ch, size=14)
d.text(20, 256, "The top element (ochre) is the bracket", size=13, anchor="start")
d.text(20, 274, "that must be closed next.", size=13, anchor="start")

d.text(330, 20, "(b) Queue in a ring buffer of 5 slots", anchor="start", bold=True)
buf, head, count = [""] * 5, 0, 0
def show(y, label):
    d.text(330, y + 16, label, size=13, anchor="start")
    live = {(head + k) % 5 for k in range(count)}
    d.cells(500, y, [buf[i] if i in live else "" for i in range(5)], fills={i: PALE["blue"] for i in live})
    d.text(518 + 36 * head, y + 43, "head", size=12, color=RED)
    d.text(684, y + 16, f"n={count}", size=12, anchor="start")
for i in range(5):
    d.text(518 + 36 * i, 44, i, size=12, color=GREY)
for y, (label, ops) in zip(range(56, 400, 64), [("enqueue A, B, C, D", "ABCD"), ("dequeue three times", "---"),
                           ("enqueue E, F", "EF"), ("enqueue G, H: full", "GH"), ("dequeue D, then E", "--")]):
    for o in ops:
        if o == "-":
            head, count = (head + 1) % 5, count - 1
        else:
            assert count < 5
            buf[(head + count) % 5] = o
            count += 1
    show(y, label)
d.save(__file__)
