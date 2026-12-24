"""Three branch predictors on the outcomes T T T N repeated four times, computed branch by branch.
Used by computer-architecture/processors/branch-prediction."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, RED

OUTCOMES = [1, 1, 1, 0] * 4


def last_outcome(outcomes):
    state = 0
    for o in outcomes:
        yield "NT"[state], state
        state = o


def counter(outcomes):
    c = 1
    for o in outcomes:
        yield str(c), int(c >= 2)
        c = min(3, c + 1) if o else max(0, c - 1)


def history(outcomes, k=3):
    table, h = {}, (0,) * k
    for o in outcomes:
        c = table.get(h, 1)
        yield str(c), int(c >= 2)
        table[h] = min(3, c + 1) if o else max(0, c - 1)
        h = h[1:] + (o,)


d = Diagram(760, 262)
X, W = 176, 32
d.text(X - 12, 30, "actual outcome", size=13, anchor="end", bold=True)
d.cells(X, 14, ["NT"[o] for o in OUTCOMES], w=W, fills={i: PALE["grey"] for i in range(16)})
d.text(X + 16 * W + 12, 30, "wrong", size=13, anchor="start", bold=True)
for r, (name, sub, f) in enumerate([("last outcome", "stored outcome", last_outcome),
                                    ("two-bit counter", "value 0 to 3", counter),
                                    ("history of 3", "counter selected", history)]):
    y, wrong = 72 + r * 56, 0
    d.text(X - 12, y + 9, name, size=13, anchor="end", bold=True)
    d.text(X - 12, y + 26, sub, size=12, anchor="end")
    for i, (label, guess) in enumerate(f(OUTCOMES)):
        bad = guess != OUTCOMES[i]
        wrong += bad
        d.box(X + i * W, y, W, 34, label, fill=PALE["red"] if bad else "#ffffff")
        if bad:
            d.text(X + i * W + W / 2, y + 42, "×", size=14, color=RED, bold=True)
    d.text(X + 16 * W + 12, y + 17, f"{wrong} of 16", size=13, anchor="start")
d.text(X + 8 * W, 246, "Cells show the state before the branch; × marks a wrong prediction. T is taken, N not taken.", size=12)
d.save(__file__)
