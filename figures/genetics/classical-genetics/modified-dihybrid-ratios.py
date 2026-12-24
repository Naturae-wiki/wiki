"""The sixteen equally likely F2 combinations of AaBb x AaBb, grouped by phenotype under six
rules of gene interaction; the ratios are counted from the enumeration.
Used by genetics/classical-genetics/gene-interaction-and-epistasis."""
import sys
from itertools import product
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg

GAMETES = [a + b for a in "Aa" for b in "Bb"]
F2 = [("A" in x[0] + y[0], "B" in x[1] + y[1]) for x, y in product(GAMETES, GAMETES)]
CLASSES = [(True, True), (True, False), (False, True), (False, False)]
N = {c: F2.count(c) for c in CLASSES}
# rule: phenotype label of A_B_, A_bb, aaB_, aabb
RULES = [("No interaction", "1234"), ("bb hides gene A", "1232"), ("A hides gene B", "1123"),
         ("Both A and B needed", "1222"), ("Either A or B enough", "1112"),
         ("B needed, A blocks it", "1121")]
FILL = {"1": "#d9b8b0", "2": "#ffffff", "3": "#b9cfdf", "4": "#ecd9a8"}

fig = Svg(660, 372)
X, U, TOP, STEP, H = 178, 23, 74, 48, 32
x = X
for c, name in zip(CLASSES, ("A_B_", "A_bb", "aaB_", "aabb")):
    w = N[c] * U
    # spaced dashes instead of "_", which the helper would read as a subscript
    fig.text(x + w / 2, 34, name.replace("_", "–"), 14, italic=True)
    fig.text(x + w / 2, 54, str(N[c]), 14)
    x += w
fig.text(14, 34, "F2 genotypes", 14, anchor="start", weight="bold")
fig.text(14, 54, "out of 16", 14, anchor="start")
fig.text(604, 54, "ratio", 14, weight="bold")
for r, (rule, code) in enumerate(RULES):
    y, x, tot = TOP + r * STEP, X, {}
    fig.text(14, y + 21, rule, 13.5, anchor="start")
    for c, k in zip(CLASSES, code):
        w = N[c] * U
        fig.rect(x, y, w, H, fill=FILL[k])
        fig.text(x + w / 2, y + 21, k, 14)
        tot[k] = tot.get(k, 0) + N[c]
        x += w
    fig.text(604, y + 21, " : ".join(map(str, sorted(tot.values(), reverse=True) if len(tot) < 3 or r != 1
                                        else [tot[k] for k in "132"])), 14, weight="bold")
fig.save(__file__)
