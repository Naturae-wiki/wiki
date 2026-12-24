"""Comparisons of linear search in a list of 8 elements, by position of the target (computed by running it).
Used by algorithms-and-data-structures/foundations/analysis-of-algorithms."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, PALE


def search(a, x):
    count = 0
    for v in a:
        count += 1
        if v == x:
            break
    return count


a = [31, 7, 25, 48, 12, 60, 3, 19]
cost = [search(a, x) for x in a + [99]]
mean = sum(cost[:-1]) / len(a)
d = Diagram(680, 340)
X, Y, S, U = 60, 270, 60, 26
d.text(X - 6, 34, "comparisons", size=13, anchor="start")
for i, c in enumerate(cost):
    x = X + 14 + i * S + (24 if i == len(a) else 0)
    d.box(x, Y - c * U, 40, c * U, fill=PALE["grey" if i == len(a) else "blue"])
    d.text(x + 20, Y - 13, c, bold=True)
    d.text(x + 20, Y + 16, "absent" if i == len(a) else i + 1, size=13)
end = X + 14 + 9 * S + 24
d.line([(X, Y), (end, Y)])
d.text(X + 4 * S, Y + 40, "position of the value sought", size=13)
my = Y - mean * U
d.shapes.append(f'<path d="M{X} {my:.1f} L{X + 8 * S + 6} {my:.1f}" stroke="{RED}" stroke-width="1.8" stroke-dasharray="6 4"/>')
d.text(X + 4, my - 13, f"average over the 8 positions: {mean}", color=RED, size=13, anchor="start")
d.text(X + 34, Y - U - 12, "best", size=13)
d.text(X + 14 + 7 * S + 20, Y - 8 * U - 12, "worst", size=13)
d.text(X + 14 + 8 * S + 44, Y - 8 * U - 12, "worst", size=13)
d.save(__file__)
