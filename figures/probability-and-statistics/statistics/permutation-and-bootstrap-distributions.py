"""Left: exact permutation distribution of the difference of means over all 70 splits.
Right: exact bootstrap distribution of the mean over all 3125 resamples of five values.
Used by permutation-tests-and-the-bootstrap."""
from collections import Counter
from itertools import combinations, product
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

data = [12, 15, 17, 20, 9, 10, 13, 14]
diffs = Counter((2 * sum(c) - sum(data)) / 4 for c in combinations(data, 4))
means = Counter(sum(r) / 5 for r in product([3, 5, 8, 9, 20], repeat=5))
d = Diagram(840, 330)
m = 8
at = d.axes(55, 265, 350, 190, [((v + 6) / 12, v) for v in (-6, -4.5, -2, 0, 2, 4.5, 6)],
            [(v / m, v) for v in (2, 4, 6)], xlabel="difference of means after relabelling",
            ylabel="number of splits")
for v, c in diffs.items():
    far = abs(v) >= 4.5
    d.line([at((v + 6) / 12, 0), at((v + 6) / 12, c / m)], color=RED if far else BLUE, lw=8)
d.text(105, 170, "4 splits", size=13, color=RED)
d.text(355, 170, "4 splits", size=13, color=RED)
d.text(230, 22, "Permutation: 70 splits", bold=True, size=15)
bins = Counter(int(v) for v in means.elements())
at = d.axes(480, 265, 330, 190, [((v - 3) / 17, v) for v in (3, 6, 9, 12, 15, 18)],
            [(v / 600, v) for v in (200, 400)], xlabel="mean of a resample", ylabel="number of resamples")
for b, c in bins.items():
    x, y = at((b - 3) / 17, c / 600)
    d.box(x, y, 330 / 17, 265 - y, fill=PALE["blue"], stroke=BLUE, lw=1)
d.line([at(6 / 17, 0), at(6 / 17, 1)], color=RED, dash="5 4")
d.text(at(6 / 17, 0)[0] + 8, 82, "sample mean 9", size=13, color=RED, anchor="start")
d.text(645, 22, "Bootstrap: 3125 resamples", bold=True, size=15)
d.save(__file__)
