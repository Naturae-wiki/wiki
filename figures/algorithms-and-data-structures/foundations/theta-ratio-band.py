"""Ratio of f(n) = 3n^2 + 10n + 5 to n^2 for n = 1..1000, entering the band between 3 and 4 at n = 11.
Used by algorithms-and-data-structures/foundations/asymptotic-notation."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

ratio = lambda n: (3 * n * n + 10 * n + 5) / (n * n)
n0 = next(n for n in range(1, 1000) if all(3 <= ratio(m) <= 4 for m in range(n, 1001)))
d = Diagram(660, 370)
X, Y, W, H, TOP = 60, 310, 570, 260, 20
ticks = [1, 10, 100, 1000]
at = d.axes(X, Y, W, H, [(math.log10(n) / 3, n) for n in ticks], [(v / TOP, v) for v in (0, 3, 4, 10, 15, 20)],
            "n (logarithmic scale)", "f(n) / n²")
pt = lambda n: at(math.log10(n) / 3, ratio(n) / TOP)
x0, y4 = at(0, 4 / TOP)
_, y3 = at(0, 3 / TOP)
d.box(X, y4, W, y3 - y4, fill=PALE["blue"], stroke="none", lw=0)
d.lines, d.shapes = d.shapes[:], d.lines  # band behind the axes and the curve
curve = [10 ** (k / 40) for k in range(121)]
path = [pt(n) for n in curve]
d.shapes.append('<path d="M' + " L".join(f"{a:.1f} {b:.1f}" for a, b in path) + f'" fill="none" stroke="{RED}" stroke-width="1.2"/>')
for n in list(range(1, 21)) + [30, 50, 100, 200, 500, 1000]:
    d.node(*pt(n), r=3, fill=RED, stroke=RED)
px, py = pt(n0)
d.shapes.append(f'<path d="M{px:.1f} {Y} L{px:.1f} {py - 60:.1f}" stroke="{INK}" stroke-width="1.2" stroke-dasharray="4 4"/>')
d.text(px + 8, py - 56, f"n₀ = {n0}: from here on 3n² ≤ f(n) ≤ 4n²", anchor="start")
d.text(pt(2)[0] + 14, pt(2)[1] - 8, "f(n) = 3n² + 10n + 5", anchor="start", color=RED)
d.text(X + W - 4, y4 - 12, "c = 4", anchor="end", size=13, color=BLUE)
d.text(X + W - 4, y3 + 13, "c = 3", anchor="end", size=13, color=BLUE)
d.save(__file__)
