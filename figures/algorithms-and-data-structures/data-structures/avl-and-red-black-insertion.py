"""Inserting 35 after 50, 30, 70, 20, 40: the two rotations of an AVL tree, and the recolouring that is
enough in a red-black tree. Used by algorithms-and-data-structures/data-structures/balanced-search-trees."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, GREY, PALE

KEYS = [50, 30, 70, 20, 40, 35]


class Node:
    def __init__(self, key):
        self.key, self.left, self.right, self.red = key, None, None, True


def link(t, k):
    """Plain search-tree insertion; returns the path from the root to the new node."""
    path, new = [t], Node(k)
    while True:
        side = "left" if k < path[-1].key else "right"
        nxt = getattr(path[-1], side)
        if nxt is None:
            setattr(path[-1], side, new)
            return path + [new]
        path.append(nxt)


def turn(t, side):
    """Rotate t towards side; returns the new root of the subtree."""
    other = "right" if side == "left" else "left"
    u = getattr(t, other)
    setattr(t, other, getattr(u, side))
    setattr(u, side, t)
    return u


def height(t):
    return 1 + max(height(t.left), height(t.right)) if t else -1


def draw(d, root, x0, y0, dx, dy, text=None, marks={}, rb=False):
    order = []

    def walk(t):
        if t:
            walk(t.left); order.append(t.key); walk(t.right)
    walk(root)

    def go(t, depth, left=False):
        x, y = x0 + order.index(t.key) * dx, y0 + depth * dy
        for c in (t.left, t.right):
            if c:
                d.edge((x, y), (x0 + order.index(c.key) * dx, y + dy), r=16)
                go(c, depth + 1, c is t.left)
        if rb:
            d.node(x, y, t.key, r=16, fill="#ffffff" if t.red else INK, stroke=RED if t.red else INK,
                   double=t.red, color=INK if t.red else "#ffffff", size=13)
        else:
            d.node(x, y, t.key, r=16, size=13, **marks.get(t.key, {}))
            b = height(t.left) - height(t.right)
            d.text(x + (-21 if left else 21), y - 14, f"{b:+d}".replace("-", "−") if b else "0", size=12, anchor="end" if left else "start",
                   color=RED if abs(b) > 1 else GREY, bold=abs(b) > 1)
    go(root, 0)


d = Diagram(720, 540)
hot = dict(fill=PALE["red"], stroke=RED, lw=3)
new = dict(fill=PALE["blue"], lw=3)

root = Node(KEYS[0])
for k in KEYS[1:]:                       # no rotation is needed before 35
    link(root, k)
d.text(15, 20, "(a) AVL: 35 inserted", size=14, anchor="start", bold=True)
draw(d, root, 32, 65, 35, 56, marks={50: hot, 35: new})
root.left = turn(root.left, "left")
d.text(260, 20, "(b) 30 rotated left", size=14, anchor="start", bold=True)
draw(d, root, 277, 65, 35, 56, marks={50: hot, 35: new})
root = turn(root, "right")
d.text(500, 20, "(c) 50 rotated right", size=14, anchor="start", bold=True)
draw(d, root, 517, 65, 35, 56, marks={35: new})

rb = Node(KEYS[0]); rb.red = False
for k in KEYS[1:]:
    path = link(rb, k)
    if k == 35:
        d.text(15, 290, "(d) Red-black: 35 inserted red", size=14, anchor="start", bold=True)
        draw(d, rb, 32, 330, 42, 56, rb=True)
    while len(path) > 2 and path[-1].red and path[-2].red:
        g, p = path[-3], path[-2]
        uncle = g.right if p is g.left else g.left
        assert uncle is not None and uncle.red        # this sequence needs recolouring only
        g.red, p.red, uncle.red = True, False, False
        path = path[:-2]
    rb.red = False
d.text(300, 290, "(e) 20, 30, 40 recoloured", size=14, anchor="start", bold=True)
draw(d, rb, 317, 330, 42, 56, rb=True)
d.node(585, 380, "", r=16, fill=INK); d.text(612, 380, "black", anchor="start")
d.node(585, 424, "", r=16, stroke=RED, double=True); d.text(612, 424, "red", anchor="start")
d.save(__file__)
