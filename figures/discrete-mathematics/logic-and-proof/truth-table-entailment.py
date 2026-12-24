"""Truth table showing that p or q, p implies r entail q or r; rows with true premises are marked.
Used by content/discrete-mathematics/logic-and-proof/propositional-logic.md"""
from itertools import product
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

cols = [("p", 60), ("q", 60), ("r", 60), ("p or q", 110), ("p implies r", 110), ("q or r", 110)]
d = Diagram(590, 362)
X0, Y0, RH = 20, 52, 32
xs = [X0]
for _, w in cols:
    xs.append(xs[-1] + w)
mid = [(xs[i] + xs[i + 1]) / 2 for i in range(len(cols))]
d.text((xs[3] + xs[5]) / 2, 15, "premises", size=13, color=BLUE)
d.text(mid[5], 15, "conclusion", size=13, color=GREEN)
for (name, _), m in zip(cols, mid):
    d.text(m, 36, name, size=16, bold=True)
for i, (p, q, r) in enumerate(product([True, False], repeat=3)):
    prem = [p or q, (not p) or r]
    y = Y0 + i * RH
    if all(prem):
        d.box(X0, y, xs[-1] - X0, RH, fill=PALE["blue"], stroke="none", lw=0)
        assert q or r
        d.text(xs[-1] + 16, y + RH / 2, "✓", size=16, color=GREEN)
    for v, m in zip([p, q, r, *prem, q or r], mid):
        d.text(m, y + RH / 2, "T" if v else "F", size=15, color=INK if v else RED)
bottom = Y0 + 8 * RH
d.line([(X0, Y0), (xs[-1], Y0)])
d.line([(X0, bottom), (xs[-1], bottom)])
for x in (xs[3], xs[5]):
    d.shapes.append(f'<path d="M{x} 26 L{x} {bottom}" stroke="{INK}" stroke-width="1"/>')
d.box(X0, bottom + 20, 24, 18, fill=PALE["blue"], stroke="none", lw=0)
d.text(X0 + 34, bottom + 29, "✓ both premises true: the conclusion must be T here, and it is", size=14, anchor="start")
d.save(__file__)
