"""Alpha-beta search on the two-level tree of the page: values returned, leaves visited in order, and the
leaves cut off. Used in machine-learning/decisions-and-learning/game-tree-search."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, BLUE, GREY, INK, OCHRE, PALE

tree = [[5, 8, 6], [3, 7, 9], [6, 4, 2]]
d = Diagram(800, 340)
root = (400, 60)
alpha, order = -99, 0
for i, leaves in enumerate(tree):
    m = (150 + 250 * i, 160)
    value, cut = 99, False
    for j, v in enumerate(leaves):
        p = (m[0] + 75 * (j - 1), 260)
        d.edge(m, p, r=20, dash="4 4" if cut else None, color=GREY if cut else INK)
        if cut:
            d.box(p[0] - 17, p[1] - 17, 34, 34, v, stroke=GREY, dash="4 4", color=GREY)
            d.text(p[0], p[1] + 32, "skipped", size=12, color="#6b645d")
        else:
            order += 1
            value = min(value, v)
            d.box(p[0] - 17, p[1] - 17, 34, 34, v, fill=PALE["grey"])
            d.text(p[0], p[1] + 32, f"visit {order}", size=12)
            cut = value <= alpha
    exact = value > alpha
    alpha = max(alpha, value)
    d.edge(root, m, r=22, lw=4 if exact else 1.5)
    d.node(*m, str(value) if exact else f"≤{value}", r=22, fill=PALE["ochre"], bold=True)
    d.text(m[0] - 34, m[1] - 4, "ABC"[i], size=15, anchor="end", bold=True)
d.node(*root, alpha, r=22, fill=PALE["blue"], bold=True)
d.text(440, 50, "MAX to move", size=13, anchor="start", color=BLUE)
d.text(780, 160, "MIN to move", size=13, anchor="end", color=OCHRE)
d.text(400, 322, "values of the final positions for MAX", size=13)
d.save(__file__)
print(alpha, order)
