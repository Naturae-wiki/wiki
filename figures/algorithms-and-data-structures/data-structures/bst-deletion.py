"""A binary search tree built by insertion, before and after deleting a key with two children.
Used by algorithms-and-data-structures/data-structures/binary-search-trees."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, GREY, PALE


class Node:
    def __init__(self, key):
        self.key, self.left, self.right = key, None, None


def insert(t, k):
    if t is None:
        return Node(k)
    if k < t.key:
        t.left = insert(t.left, k)
    elif k > t.key:
        t.right = insert(t.right, k)
    return t


def delete(t, k):
    if k < t.key:
        t.left = delete(t.left, k)
    elif k > t.key:
        t.right = delete(t.right, k)
    elif t.left is None or t.right is None:
        return t.left or t.right
    else:
        s = t.right
        while s.left:
            s = s.left
        t.key, t.right = s.key, delete(t.right, s.key)
    return t


def inorder(t):
    return inorder(t.left) + [t.key] + inorder(t.right) if t else []


def draw(d, t, x0, dx, y0, dy, marks, order):
    pos = lambda n, depth: (x0 + order.index(n.key) * dx, y0 + depth * dy)

    def go(n, depth):
        for c in (n.left, n.right):
            if c:
                d.edge(pos(n, depth), pos(c, depth + 1), r=17)
                go(c, depth + 1)
        d.node(*pos(n, depth), n.key, r=17, **marks.get(n.key, {}))
    go(t, 0)


t = None
for k in [50, 30, 70, 20, 40, 60, 80, 35, 45]:
    t = insert(t, k)
d = Diagram(720, 300)
d.text(20, 22, "(a) Before deleting 30", size=15, anchor="start", bold=True)
d.text(385, 22, "(b) After", size=15, anchor="start", bold=True)
order = inorder(t)
draw(d, t, 30, 37, 65, 58, {30: dict(fill=PALE["red"], stroke=RED, lw=3), 35: dict(fill=PALE["blue"], lw=3)}, order)
d.text(105, 97, "deleted", size=13, color=RED, anchor="end")
d.text(110, 268, "successor of 30", size=13)
d.line([(355, 30), (355, 285)], color=GREY, dash="4 4")
t = delete(t, 30)
draw(d, t, 395, 40, 65, 58, {35: dict(fill=PALE["blue"], lw=3)}, inorder(t))
d.save(__file__)
