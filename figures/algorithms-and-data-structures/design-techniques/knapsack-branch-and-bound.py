"""Branch and bound tree of a four-item knapsack with fractional bounds (computed).
Used by algorithms-and-data-structures/design-techniques/backtracking-and-branch-and-bound."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

ITEMS, W = [(2, 12), (5, 25), (4, 18), (3, 12)], 10


def bound(k, room, value):
    for w, v in ITEMS[k:]:
        if w > room:
            return value + v * room / w
        room, value = room - w, value + v
    return value


best, nodes = 0, []


def visit(k, room, value, x, parent, label):
    global best
    best = max(best, value)
    b = bound(k, room, value)
    cut = b <= best
    me = len(nodes)
    y = 50 + 78 * k
    nodes.append((x, y))
    if parent is not None:
        px, py = nodes[parent]
        d.line([(px, py + 24), (x, y - 24)])
        side = -1 if x < px else 1
        d.text((px + x) / 2 + side * (18 if px != x else 8), (py + y) / 2 - (5 if px != x else 0), label, size=13, anchor="end" if side < 0 else "start")
    dead = cut and k < len(ITEMS)
    d.box(x - 56, y - 24, 112, 48, f"value {value}\nbound {b:g}", r=6, size=13, dash="5 4" if dead else None,
          fill=PALE["red"] if dead else PALE["green"] if k == 4 and value == 49 else "#ffffff")
    d.text(x + 60, y - 14, f"({me + 1})", size=12, anchor="start", color=GREY)
    if dead:
        d.text(x, y + 36, f"cut: not above {best}", size=12)
    if cut or k == len(ITEMS):
        return
    w, v = ITEMS[k]
    dx = [150, 120, 110, 80][k]
    if w <= room:
        visit(k + 1, room - w, value + v, x - dx if k != 2 else x - 80, me, f"take {k + 1}")
        visit(k + 1, room, value, x + dx, me, f"leave {k + 1}")
    else:
        visit(k + 1, room, value, x, me, f"leave {k + 1} (too heavy)")


d = Diagram(720, 410)
visit(0, W, 0, 450, None, "")
d.save(__file__)
