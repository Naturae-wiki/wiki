"""Growth of a dynamic array that doubles: one resize step by step, and the cost of each of
17 appends. Costs are computed by simulating the array.
Used by algorithms-and-data-structures/data-structures/dynamic-arrays."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(680, 500)
# top: the append of E to a full block of 4
d.text(20, 20, "(a) Appending E when size = capacity = 4", anchor="start", bold=True)
d.text(20, 58, "old block, full", size=13, anchor="start")
d.cells(200, 42, "ABCD", fills={i: PALE["blue"] for i in range(4)})
for i in range(4):
    d.line([(218 + 36 * i, 76), (218 + 36 * i, 104)], color=BLUE, arrow=True)
d.text(352, 90, "copy 4 elements, then free the old block", size=13, anchor="start", color=BLUE)
d.text(20, 122, "new block, capacity 8", size=13, anchor="start")
d.cells(200, 106, ["A", "B", "C", "D", "E", "", "", ""], fills={**{i: PALE["blue"] for i in range(4)}, 4: PALE["ochre"]})
d.text(362, 152, "written", size=13, color=OCHRE)
d.text(436, 152, "spare", size=13)

# bottom: simulated costs
costs, size, cap = [], 0, 1
for _ in range(17):
    c = 1
    if size == cap:
        c += size
        cap *= 2
    size += 1
    costs.append(c)
top = 18
d.text(20, 190, "(b) Elements written by each append, starting from capacity 1", anchor="start", bold=True)
f = d.axes(60, 455, 590, 215, [((n - 0.5) / 17, n) for n in range(1, 18)],
           [(v / top, v) for v in (0, 3, 6, 9, 12, 15, 18)], "number of the append")
for n, c in enumerate(costs, 1):
    x, y = f((n - 0.5) / 17, c / top)
    d.box(x - 11, y, 22, 455 - y, fill=PALE["red"] if c > 1 else PALE["blue"], stroke=RED if c > 1 else BLUE)
    d.text(x, y - 11, c, size=12)
d.save(__file__)
print(costs, sum(costs))
