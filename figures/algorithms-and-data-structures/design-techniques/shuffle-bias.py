"""Exact counts of the results of the naive shuffle and of Fisher-Yates for three items (page: random-sampling-and-shuffling)."""
import sys
from collections import Counter
from itertools import permutations, product
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE


def run(steps):
    a = list("abc")
    for i, j in steps:
        a[i], a[j] = a[j], a[i]
    return "".join(a)


naive = Counter(run(enumerate(c)) for c in product(range(3), repeat=3))
fy = Counter(run([(2, j), (1, k)]) for j in range(3) for k in range(2))
d = Diagram(720, 330)
for x0, title, cnt, tot, col in ((60, "any position: 27 sequences", naive, 27, "red"), (410, "Fisher-Yates: 6 sequences", fy, 6, "blue")):
    d.text(x0 + 135, 18, title, size=15, bold=True)
    base, sc = 265, 1080
    fair = base - sc / 6
    for i, p in enumerate(map("".join, permutations("abc"))):
        h = sc * cnt[p] / tot
        d.box(x0 + 5 + 45 * i, base - h, 34, h, fill=PALE[col])
        d.text(x0 + 22 + 45 * i, base + 15, p, size=14, mono=True)
        d.text(x0 + 22 + 45 * i, base - 14, cnt[p], size=14, bold=True)
    d.line([(x0 - 5, base), (x0 + 275, base)])
    d.shapes.append(f'<path d="M{x0-5} {fair} H{x0+275}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="6 4"/>')
    d.text(x0 + 135, 45, "dashed line: probability 1/6", size=12)
d.text(360, 312, "Height of a bar: probability of the order. Number in the bar: sequences that lead to it.", size=13)
d.save(__file__)
