"""Backtracking tree of the four queens problem up to the first solution, with the boards of two nodes (computed).
Used by algorithms-and-data-structures/design-techniques/backtracking-and-branch-and-bound."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

N = 4
nodes, done = [], []


def search(cols, parent):
    me = len(nodes)
    nodes.append((tuple(cols), parent))
    if len(cols) == N:
        done.append(me)
        return
    for c in range(1, N + 1):
        if done:
            return
        if all(c != q and abs(c - q) != len(cols) - r for r, q in enumerate(cols)):
            search(cols + [c], me)


search([], None)
kids = {i: [k for k, (_, p) in enumerate(nodes) if p == i] for i in range(len(nodes))}
xs, leaf = {}, [0]


def place(i):
    if not kids[i]:
        xs[i] = 60 + 100 * leaf[0]
        leaf[0] += 1
    else:
        for k in kids[i]:
            place(k)
        xs[i] = sum(xs[k] for k in kids[i]) / len(kids[i])


place(0)
d = Diagram(660, 370)
XY = lambda i: (xs[i], 36 + 70 * len(nodes[i][0]))
for i, (cols, p) in enumerate(nodes):
    if p is not None:
        d.edge(XY(p), XY(i))
    ok, dead = i in done, not kids[i] and i not in done
    d.node(*XY(i), cols[-1] if cols else "", fill=PALE["green"] if ok else PALE["red"] if dead else "#ffffff",
           bold=True, double=ok)
    if dead:
        d.text(XY(i)[0], XY(i)[1] + 30, "dead end", size=12)
    if ok:
        d.text(XY(i)[0], XY(i)[1] + 32, "solution", size=12)


def board(x, y, cols, title):
    for r in range(N):
        for c in range(N):
            hit = r == len(cols) and any(c + 1 == q or abs(c + 1 - q) == r - k for k, q in enumerate(cols))
            d.box(x + 26 * c, y + 26 * r, 26, 26, "Q" if r < len(cols) and cols[r] == c + 1 else "x" if hit else "",
                  fill=PALE["red"] if hit else "#ffffff", stroke=GREY, lw=1, size=14, bold=r < len(cols))
    d.text(x + 52, y + 122, title, size=13)


board(420, 40, (1, 3), "after 1, 3: row 3 blocked")
board(420, 210, nodes[done[0]][0], "the solution 2, 4, 1, 3")
d.save(__file__)
