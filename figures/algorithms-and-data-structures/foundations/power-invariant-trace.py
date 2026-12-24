"""Trace of fast exponentiation for 3^13 with the invariant r * b^e evaluated in every state.
Used by algorithms-and-data-structures/foundations/loop-invariants-and-correctness."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREEN, PALE

x, n = 3, 13
r, b, e = 1, x, n
rows, notes = [(r, b, e)], []
while e > 0:
    notes.append("e odd: r = r·b" if e % 2 else "e even: r unchanged")
    if e % 2:
        r *= b
    b, e = b * b, e // 2
    rows.append((r, b, e))

d = Diagram(700, 330)
X, Y, RH = 20, 54, 50
ws = [70, 90, 100, 60, 120]
xs = [X + sum(ws[:i]) for i in range(5)]
for a, w, h in zip(xs, ws, ("test", "r", "b", "e", "r · bᵉ")):
    d.text(a + w / 2, Y - 18, h, bold=True)
for i, (r, b, e) in enumerate(rows):
    y = Y + i * RH
    vals = (i + 1, r, b, e, r * b ** e)
    for k, (a, w, v) in enumerate(zip(xs, ws, vals)):
        d.box(a, y, w, RH, v, lw=0.9, fill=PALE["green"] if k == 4 else PALE["grey"] if e == 0 else "#ffffff", bold=k == 4)
right = xs[-1] + ws[-1]
for i, s in enumerate(notes):
    y0, y1 = Y + (i + 0.5) * RH, Y + (i + 1.5) * RH
    d.line([(right + 2, y0 + 4), (right + 22, y0 + 4), (right + 22, y1 - 4), (right + 4, y1 - 4)], arrow=True)
    d.text(right + 32, (y0 + y1) / 2, s, size=13, anchor="start")
d.save(__file__)
