"""Two relations on {1,2,3,4} as grids: every row marked against one full column.
Used by content/discrete-mathematics/logic-and-proof/predicate-logic.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

D = [1, 2, 3, 4]
rels = [("(a)  y = x + 1, or x = 4 and y = 1", lambda x, y: y == x + 1 or (x == 4 and y == 1)),
        ("(b)  y = 3 or x = y", lambda x, y: y == 3 or x == y)]
d = Diagram(660, 310)
S = 42
for k, (title, R) in enumerate(rels):
    ox, oy = 85 + k * 330, 66
    d.text(ox + 2 * S, 16, title, size=14, bold=True)
    d.text(ox + 4 * S + 22, oy - 13, "y", size=15, italic=True)
    d.text(ox - 16, oy - 13, "x", size=15, italic=True)
    for j, y in enumerate(D):
        d.text(ox + (j + .5) * S, oy - 13, y)
        full = all(R(x, y) for x in D)
        for i, x in enumerate(D):
            d.box(ox + j * S, oy + i * S, S, S, fill=PALE["ochre"] if full else "#ffffff", stroke=GREY, lw=1)
            if R(x, y):
                d.node(ox + (j + .5) * S, oy + (i + .5) * S, r=8, fill=BLUE, stroke=BLUE)
    if any(all(R(x, y) for x in D) for y in D):
        d.box(ox + 2 * S, oy, S, 4 * S, stroke=RED, lw=3)
    for i, x in enumerate(D):
        d.text(ox - 16, oy + (i + .5) * S, x)
    fe = all(any(R(x, y) for y in D) for x in D)
    ef = any(all(R(x, y) for x in D) for y in D)
    d.text(ox - 24, 260, f"for all x there is y: {'true' if fe else 'false'} (dot in every row)", size=13, anchor="start")
    d.text(ox - 24, 284, f"there is y for all x: {'true' if ef else 'false'} ({'column 3 is full' if ef else 'no full column'})", size=13, anchor="start")
d.save(__file__)
