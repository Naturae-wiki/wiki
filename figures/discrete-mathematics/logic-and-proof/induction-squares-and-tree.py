"""Sums of odd numbers as nested L-shaped strips, and a full binary tree with leaf and internal counts.
Used by content/discrete-mathematics/logic-and-proof/mathematical-induction.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(690, 330)
S, ox, oy = 48, 40, 60
n = 4
fills = [PALE["blue"], PALE["ochre"], PALE["green"], PALE["red"]]
d.text(ox + 2 * S, 16, "(a) 1 + 3 + 5 + 7 = 16", bold=True)
counts = [0] * n
for i in range(n):
    for j in range(n):
        L = max(i, j)
        counts[L] += 1
        d.box(ox + j * S, oy + i * S, S, S, fill=fills[L], stroke="#b8b0a8", lw=1)
for L in range(n):
    d.box(ox, oy, (L + 1) * S, (L + 1) * S, lw=2.2)
    d.text(ox + (L + .5) * S, oy + (L + .5) * S, f"+{counts[L]}" if L else counts[L], size=16, bold=True)
    d.text(ox + (L + .5) * S, oy + n * S + 18, f"{L + 1}² = {sum(counts[:L + 1])}", size=12)
d.text(ox + 2 * S, 310, "strip n + 1 adds 2n + 1 cells", size=13)

tree = (("", ("", "")), ("", ""))
def count(t):
    if t == "":
        return 1, 0
    (a, b), (c, e) = count(t[0]), count(t[1])
    return a + c, b + e + 1
def draw(t, x, y, dx):
    if t == "":
        d.box(x - 11, y - 11, 22, 22, fill=PALE["green"], stroke=GREEN)
        return
    l, i = count(t)
    assert l == i + 1
    d.node(x, y, f"{l}, {i}", r=20, fill=PALE["blue"])
    for s, side in ((-1, t[0]), (1, t[1])):
        d.lines.append(f'<path d="M{x} {y} L{x + s * dx} {y + 66}" stroke="{INK}" stroke-width="1.5"/>')
        draw(side, x + s * dx, y + 66, dx * .52)
d.text(490, 16, "(b) leaves = internal nodes + 1", bold=True)
draw(tree, 490, 60, 100)
d.text(490, 310, "circle: leaves, internal nodes below and including it;  square: leaf", size=12)
d.save(__file__)
