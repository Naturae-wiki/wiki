"""The 16-bit Bloom filter of the worked example: three keys inserted, two queries (positions computed).
Used by algorithms-and-data-structures/data-structures/bloom-filters."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, PALE


def positions(x):
    return [(a * x % 101) % 16 for a in (7, 13, 29)]


d = Diagram(740, 330)
X, W, Y, H = 60, 40, 146, 42
keys, queries = [18, 42, 77], [16, 50]
bits = [0] * 16
for x in keys:
    for p in positions(x):
        bits[p] = 1
d.cells(X, Y, [""] * 16, w=W, h=H, fills={i: PALE["blue"] for i, b in enumerate(bits) if b})
for i in range(16):
    d.text(X + (i + .5) * W, Y + 14, bits[i], size=15, bold=bool(bits[i]))
    d.text(X + (i + .5) * W, Y + H - 9, i, size=12, color=INK)
styles = [(BLUE, None), (RED, "7 4"), (GREEN, "2 3")]
d.text(X, 22, "insert", bold=True, anchor="start")
for x, cx, (col, dash) in zip(keys, (440, 260, 600), styles):
    d.box(cx - 24, 34, 48, 28, x, stroke=col, bold=True)
    for p in positions(x):
        d.line([(cx, 62), (X + (p + .5) * W, Y - 2)], color=col, dash=dash, arrow=True)
d.text(X, 308, "query", bold=True, anchor="start")
for x, cx, (col, dash) in zip(queries, (400, 600), ((INK, None), (OCHRE, "7 4"))):
    d.box(cx - 24, 262, 48, 28, x, stroke=col, bold=True)
    for p in positions(x):
        d.line([(cx, 262), (X + (p + .5) * W, Y + H + 2)], color=col, dash=dash, arrow=True)
    hit = all(bits[p] for p in positions(x))
    d.text(cx, 308, "all 1: \"maybe\" (false)" if hit else "a 0 found: \"no\"", size=13)
d.save(__file__)
