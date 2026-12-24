"""Eight lanes executing an if/else in lockstep: which lanes are active at each step.
Used by computer-architecture/memory-and-parallelism/graphics-processing-units."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

X = [3, -1, 4, -5, 9, -2, 6, 8]
positive, negative = [x > 0 for x in X], [x <= 0 for x in X]
STEPS = ([("compare x with 0", [True] * 8, "grey")] + [(f"A{i}  (x > 0)", positive, "blue") for i in range(1, 5)]
         + [(f"B{i}  (x ≤ 0)", negative, "ochre") for i in range(1, 3)] + [("store the result", [True] * 8, "grey")])

d = Diagram(720, 372)
X0, W, H = 190, 48, 32
for i, x in enumerate(X):
    d.text(X0 + (i + .5) * W, 18, f"lane {i}", size=12)
    d.text(X0 + (i + .5) * W, 38, str(x).replace("-", "−"), size=14, bold=True)
d.text(X0 - 14, 38, "x =", size=14, anchor="end", bold=True)
d.text(X0 + 8 * W + 14, 38, "active", size=13, anchor="start", bold=True)
total = 0
for r, (name, mask, tone) in enumerate(STEPS):
    y = 54 + r * H
    d.text(X0 - 14, y + H / 2, name, size=13, anchor="end")
    for i, on in enumerate(mask):
        d.box(X0 + i * W, y, W, H, name.split()[0][:2] if on and len(name.split()[0]) == 2 else ("run" if on else "idle"),
              fill=PALE[tone] if on else "#ffffff", size=12, color="#2b2724" if on else "#6f6963")
    total += sum(mask)
    d.text(X0 + 8 * W + 14, y + H / 2, f"{sum(mask)} of 8", size=13, anchor="start")
d.text(X0 + 4 * W, 54 + 8 * H + 26, f"{total} of {8 * len(STEPS)} places used: {total / 8 / len(STEPS):.0%}", size=14, bold=True)
d.save(__file__)
