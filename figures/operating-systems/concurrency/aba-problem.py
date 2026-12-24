"""The ABA problem on a linked stack: P's compare-and-swap succeeds although the stack has changed.
Used by operating-systems/concurrency/lock-free-programming."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, PALE

d = Diagram(760, 340)
X = {"A": 440, "B": 550, "C": 660}
stack = ["A", "B", "C"]
rows = [("1. P reads head = A, next = B,", "   and is suspended", list(stack), "A")]
stack.pop(0); stack.pop(0); stack.insert(0, "A")
rows.append(("2. Q pops A, pops B, frees B,", "   and pushes A again", list(stack), "A"))
rows.append(("3. P: CAS(head, A, B) succeeds,", "   the head is a freed node", list(stack), "B"))
for i, (s, t, st, head) in enumerate(rows):
    y = 60 + i * 110
    d.text(16, y - 10, s, anchor="start"); d.text(16, y + 10, t, anchor="start")
    d.box(300, y - 16, 60, 32, "head", fill=PALE["blue"])
    for n, x in X.items():
        freed = n not in st
        d.box(x - 24, y - 18, 48, 36, n, fill=PALE["red"] if freed else "#ffffff", dash="5 4" if freed else None)
        if freed:
            d.text(x, y + 32, "freed", size=13, color=RED)
    for a, b in zip(st, st[1:]):
        if X[b] - X[a] > 120:
            d.line([(X[a], y - 18), (X[a], y - 36), (X[b], y - 36), (X[b], y - 18)], arrow=True)
        else:
            d.line([(X[a] + 24, y), (X[b] - 24, y)], arrow=True)
    if head == "A":
        d.line([(360, y), (X["A"] - 24, y)], arrow=True)
    else:
        d.line([(330, y + 16), (330, y + 46), (X["B"] - 48, y + 46), (X["B"] - 48, y), (X["B"] - 24, y)], color=RED, lw=2, arrow=True)
d.save(__file__)
