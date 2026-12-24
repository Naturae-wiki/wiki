"""Skip list with the search path for 26, for the page skip-lists."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, GREY, PALE

keys = [3, 7, 12, 19, 21, 26, 31, 40]
heights = [1, 2, 1, 4, 1, 2, 3, 1]
target, top = 26, 4
d = Diagram(740, 270)
X = lambda i: 110 + 68 * i          # column centre; column 0 is the header
Y = lambda k: 210 - 48 * (k - 1)    # row centre
cols = [("H", top)] + list(zip(keys, heights))
W, H = 38, 28
path, at = [], 0
visited = {(0, top)}
for k in range(top, 0, -1):
    d.text(38, Y(k), f"level {k}", size=13)
    nodes = [i for i, (_, h) in enumerate(cols) if h >= k]
    for a, b in zip(nodes, nodes[1:]):
        go = a == at and cols[b][0] < target
        d.line([(X(a) + W / 2, Y(k)), (X(b) - W / 2, Y(k))], color=RED if go else GREY, lw=3.5 if go else 1.3, arrow=True)
        if go:
            at = b
        if go:
            visited.add((b, k))
    d.line([(X(nodes[-1]) + W / 2, Y(k)), (X(8) + 42, Y(k))], color=GREY, lw=1.3)
    d.line([(X(8) + 42, Y(k) - 7), (X(8) + 42, Y(k) + 7)], color=GREY)
    if k > 1:
        d.line([(X(at), Y(k) + H / 2), (X(at), Y(k - 1) - H / 2)], color=RED, lw=3.5, arrow=True)
        visited.add((at, k - 1))
for i, (key, h) in enumerate(cols):
    for k in range(1, h + 1):
        f = PALE["red"] if (i, k) in visited else PALE["green"] if key == target else "#ffffff"
        d.box(X(i) - W / 2, Y(k) - H / 2, W, H, key, fill=f, bold=(i, k) in visited)
d.text(X(6), 248, "found", size=13)
d.save(__file__)
