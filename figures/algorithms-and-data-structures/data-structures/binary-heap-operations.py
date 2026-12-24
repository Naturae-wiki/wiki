"""A min-heap as an array and as a tree, before and after inserting 3, and after removing the minimum.
Used by algorithms-and-data-structures/data-structures/heaps-and-priority-queues."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, GREY, PALE


def sift_up(a, i):
    path = [i]
    while i and a[i] < a[(i - 1) // 2]:
        p = (i - 1) // 2
        a[i], a[p], i = a[p], a[i], p
        path.append(i)
    return path


def sift_down(a, i):
    path = [i]
    while True:
        c = min((j for j in (2 * i + 1, 2 * i + 2) if j < len(a)), key=a.__getitem__, default=None)
        if c is None or a[i] <= a[c]:
            return path
        a[i], a[c], i = a[c], a[i], c
        path.append(i)


def draw(d, a, x, title, path):
    """The tree and its array; path holds the indices visited by the moving key, the last one is its place."""
    d.text(x + 5, 20, title, size=14, anchor="start", bold=True)
    pos = {0: (110, 68), 1: (58, 128), 2: (165, 128), 3: (30, 192), 4: (84, 192), 5: (139, 192), 6: (191, 192)}
    for i in range(1, len(a)):
        (u, v), (s, t) = pos[(i - 1) // 2], pos[i]
        on = i in path and (i - 1) // 2 in path
        d.edge((x + u, v), (x + s, t), r=17, lw=4 if on else 1.5)
    fills = {i: PALE["ochre"] for i in path}
    fills[path[-1]] = PALE["blue"]
    for i, k in enumerate(a):
        u, v = pos[i]
        d.node(x + u, v, k, r=17, fill=fills.get(i, "#ffffff"), lw=3 if i == path[-1] else 1.5)
        d.text(x + u, v + 26 if i > 2 else v - 26, i, size=12, color=GREY)
    d.cells(x + 5, 252, a, w=30, h=30, fills=fills)
    for i in range(len(a)):
        d.text(x + 20 + 30 * i, 294, i, size=12, color=GREY)


d = Diagram(720, 312)
a = [2, 5, 4, 9, 7, 8]
draw(d, a[:], 0, "(a) A min-heap", [0])
a.append(3)
draw_path = sift_up(a, len(a) - 1)
draw(d, a[:], 245, "(b) After inserting 3", draw_path)
a[0] = a.pop()
draw_path = sift_down(a, 0)
draw(d, a[:], 490, "(c) After removing 2", draw_path)
print(a)
d.save(__file__)
