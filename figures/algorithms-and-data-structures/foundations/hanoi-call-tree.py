"""Call tree of the Towers of Hanoi with 3 discs, moves numbered in order, and the stack at move 3 (computed).
Used by algorithms-and-data-structures/foundations/recursion."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, PALE

d = Diagram(720, 330)
moves, stack, snapshot = [], [], []
LEVEL = {3: 60, 2: 155, 1: 250}


def hanoi(n, s, t, sp, parent):
    if n == 0:
        return
    stack.append((n, s, t))
    calls.append([n, s, t, parent, None])
    me = len(calls) - 1
    hanoi(n - 1, s, sp, t, me)
    moves.append((n, s, t))
    calls[me][4] = len(moves)
    if len(moves) == 3:
        snapshot.extend(stack)
        active.append(me)
    hanoi(n - 1, sp, t, s, me)
    stack.pop()


calls, active = [], []
hanoi(3, "A", "C", "B", None)
pos = {i: (-20 + 62 * c[4], LEVEL[c[0]]) for i, c in enumerate(calls)}
for i, (n, s, t, parent, k) in enumerate(calls):
    x, y = pos[i]
    if parent is not None:
        d.edge(pos[parent], (x, y))
    d.node(x, y, n, fill=PALE["ochre"] if i in active else "#ffffff", lw=2.4 if i in active else 1.5, bold=True)
    if n == 1:
        d.text(x, y + 30, f"{k}: {s} → {t}", size=13)
    else:
        d.text(x + 25, y - 2, f"{k}: {s} → {t}", size=13, anchor="start")
d.text(228, 22, "calls, with their moves numbered in order", size=13)
d.text(570, 108, "stack at move 3", size=13)
for i, (n, s, t) in enumerate(snapshot):
    y = 230 - 50 * i
    d.box(480, y, 180, 50, f"n = {n}\nfrom {s} to {t}", fill=PALE["ochre"] if i == len(snapshot) - 1 else PALE["grey"], size=13)
d.text(668, 230 - 50 * len(snapshot) + 75, "top", size=13, anchor="start")
d.save(__file__)
