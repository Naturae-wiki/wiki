"""A B-tree of order 5: after inserting 1..16, after 17 (both computed by insertion), and after
deleting 10 from the first tree by borrowing from the right sibling.
Used by algorithms-and-data-structures/data-structures/b-trees."""
import copy
import sys
from bisect import bisect_left
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

M = 5


def add(nd, x):
    keys, kids = nd
    i = bisect_left(keys, x)
    if kids:
        up = add(kids[i], x)
        if up:
            keys.insert(i, up[0])
            kids.insert(i + 1, up[1])
    else:
        keys.insert(i, x)
    if len(keys) == M:
        c = M // 2
        med, right = keys[c], [keys[c + 1:], kids[c + 1:]]
        del keys[c:], kids[c + 1:]
        return med, right


def insert(root, x):
    up = add(root, x)
    return [[up[0]], [root, up[1]]] if up else root


root = [[], []]
for x in range(1, 17):
    root = insert(root, x)
a = copy.deepcopy(root)
b = insert(root, 17)
c = copy.deepcopy(a)
leaf, sib = c[1][3], c[1][4]
leaf[0].remove(10)
leaf[0].append(c[0][3])
c[0][3] = sib[0].pop(0)

W, H, DY = 27, 28, 66
d = Diagram(780, 520)


def draw(nd, x, y, gap, marks):
    """Draw the subtree with its leaves starting at x; return (centre, right end)."""
    keys, kids = nd
    w = len(keys) * W
    if kids:
        cs, end = [], x
        for k in kids:
            cx, end = draw(k, end, y + DY, gap, marks)
            cs.append(cx)
            end += gap
        end -= gap
        cx = (cs[0] + cs[-1]) / 2
        for i, k in enumerate(cs):
            d.line([(cx - w / 2 + i * W, y + H), (k, y + DY)])
    else:
        cx, end = x + w / 2, x + w
    full = len(keys) == M - 1
    d.cells(cx - w / 2, y, keys, w=W, h=H, fills={i: PALE["ochre"] if marks and k in marks else
            PALE["blue"] if full else "#ffffff" for i, k in enumerate(keys)}, size=13)
    return cx, end


d.text(20, 18, "(a) after inserting 1 to 16", anchor="start", bold=True)
draw(a, 60, 38, 26, ())
d.text(20, 178, "(b) after inserting 17", anchor="start", bold=True)
draw(b, 60, 194, 26, ())
d.text(20, 396, "(c) after deleting 10 from (a)", anchor="start", bold=True)
draw(c, 60, 418, 26, (12, 13))
d.text(560, 46, "shaded blue: full node", anchor="start", size=13)
d.text(560, 194, "15 moved up, then 9", anchor="start", size=13)
d.text(560, 432, "12 came down, 13 went up", anchor="start", size=13)
d.save(__file__)
