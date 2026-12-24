"""Count-min table with two rows and four columns after 18 arrivals; the cells read for item 4.

Used by content/algorithms-and-data-structures/data-structures/sketches-for-data-streams.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

freq = {1: 7, 2: 1, 3: 2, 4: 4, 5: 1, 6: 3}
params, query = [(3, 1), (5, 2)], 4
h = lambda i, x: (params[i][0] * x + params[i][1]) % 11 % 4

d = Diagram(720, 290)
W, H, X, Y = 115, 80, 100, 55
for c in range(4):
    d.text(X + W * (c + .5), 35, f"column {c}", size=13)
read = []
for i in range(2):
    y = Y + i * (H + 20)
    d.text(X - 12, y + H / 2, f"row {i + 1}", anchor="end")
    for c in range(4):
        items = [x for x in freq if h(i, x) == c]
        hit = h(i, query) == c
        total = sum(freq[x] for x in items)
        d.box(X + c * W, y, W, H, fill=PALE["ochre"] if hit else "#ffffff", lw=1.5)
        d.text(X + (c + .5) * W, y + 27, total, size=22, bold=hit)
        d.text(X + (c + .5) * W, y + 59, ("items " if len(items) > 1 else "item ") + ", ".join(map(str, items)), size=13)
        if hit:
            read.append(total)
    d.text(X + 4 * W + 14, y + H / 2, f"reads {read[-1]}", color=RED, anchor="start")
d.text(X + 2 * W, 262, f"estimate for item {query}: min({read[0]}, {read[1]}) = {min(read)}", color=RED, size=15)
d.save(__file__)
