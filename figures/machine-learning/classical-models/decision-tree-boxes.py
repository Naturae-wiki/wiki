"""Decision tree grown greedily by information gain on ten points, and the boxes it cuts the plane into.
Used by machine-learning/classical-models/decision-trees-and-random-forests."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, BLUE, PALE

DATA = [(1, 3, 0), (2, 1, 0), (2, 5, 1), (3, 4, 0), (4, 2, 0), (5, 5, 1), (5, 1, 0), (6, 4, 1), (7, 2, 0), (8, 4, 1)]


def entropy(rows):
    ones = sum(r[2] for r in rows)
    return -sum(c / len(rows) * math.log2(c / len(rows)) for c in (ones, len(rows) - ones) if c)


def grow(rows):
    best = (0, None, None)
    for f in (0, 1):
        v = sorted({r[f] for r in rows})
        for a, b in zip(v, v[1:]):
            t = (a + b) / 2
            L, R = [r for r in rows if r[f] <= t], [r for r in rows if r[f] > t]
            g = entropy(rows) - (len(L) * entropy(L) + len(R) * entropy(R)) / len(rows)
            if g > best[0] + 1e-12:
                best = (g, f, t)
    if best[1] is None:
        return {"rows": rows}
    _, f, t = best
    return {"rows": rows, "f": f, "t": t, "L": grow([r for r in rows if r[f] <= t]),
            "R": grow([r for r in rows if r[f] > t])}


tree = grow(DATA)
d = Diagram(780, 370)
d.text(16, 18, "(a)", bold=True, anchor="start")
d.text(424, 18, "(b)", bold=True, anchor="start")


def draw(node, x, y):
    ones = sum(r[2] for r in node["rows"])
    counts = f"{len(node['rows']) - ones} and {ones}"
    if "f" not in node:
        d.box(x - 38, y - 24, 76, 48, f"class {node['rows'][0][2]}\n{counts}", size=13,
              fill=PALE["ochre" if ones else "blue"])
        return
    for side, dx, lab in (("L", -80, "yes"), ("R", 80, "no")):
        d.line([(x + dx * 0.4, y + 24), (x + dx, y + 66)], arrow=True)
        d.text(x + dx * 0.7 + (-18 if dx < 0 else 16), y + 42, lab, size=12)
        draw(node[side], x + dx, y + 90)
    d.box(x - 52, y - 24, 104, 48, f"x{'₁₂'[node['f']]} ≤ {node['t']:g}?\n{counts}", size=13, fill="#ffffff", r=8)


draw(tree, 150, 56)
X, Y, SX, SY = 470, 326, 32, 48
px, py = lambda v: X + v * SX, lambda v: Y - v * SY


def boxes(node, x0, x1, y0, y1):
    if "f" not in node:
        d.box(px(x0), py(y1), (x1 - x0) * SX, (y1 - y0) * SY, lw=1.2,
              fill=PALE["ochre" if node["rows"][0][2] else "blue"])
    elif node["f"] == 0:
        boxes(node["L"], x0, node["t"], y0, y1), boxes(node["R"], node["t"], x1, y0, y1)
    else:
        boxes(node["L"], x0, x1, y0, node["t"]), boxes(node["R"], x0, x1, node["t"], y1)


boxes(tree, 0, 9, 0, 6)
for a, b, c in DATA:
    if c:
        d.box(px(a) - 6, py(b) - 6, 12, 12, fill=RED, stroke=RED)
    else:
        d.node(px(a), py(b), r=7, stroke=BLUE, lw=2.2)
for v in range(0, 10, 1):
    d.text(px(v), Y + 13, v, size=12)
for v in range(1, 7):
    d.text(X - 12, py(v), v, size=12)
d.text(px(9) + 14, Y + 13, "x₁")
d.text(X - 14, py(6) - 18, "x₂")
d.node(560, 19, r=7, stroke=BLUE, lw=2.2)
d.text(572, 19, "class 0", size=13, anchor="start")
d.box(644, 13, 12, 12, fill=RED, stroke=RED)
d.text(662, 19, "class 1", size=13, anchor="start")
d.save(__file__)
