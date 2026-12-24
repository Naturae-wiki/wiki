"""Nested characters in seven vertebrates, and the tree they imply.

Used by evolutionary-biology/mechanisms-of-evolution/evidence-for-evolution.
The script checks that the characters are nested, counts the rooted trees,
and computes the chance that shuffled columns with the same totals would be nested too.
"""
import sys
from itertools import combinations
from math import comb
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import BLUE, INK, RED, Svg

SPECIES = ["trout", "frog", "lizard", "kangaroo", "mouse", "macaque", "human"]
SHORT = [("four", "limbs"), ("amnion", ""), ("hair,", "milk"), ("complex", "placenta*"), ("flat", "nails")]
FIRST = [1, 2, 3, 4, 5]  # each character is present from this species downward
SETS = [frozenset(range(f, 7)) for f in FIRST]


def nested(sets):
    return all(a <= b or b <= a or not a & b for a, b in combinations(sets, 2))


def chance():
    """Exact chance that independent shuffles of the columns are pairwise nested or disjoint."""
    n = len(SPECIES)
    options = [[frozenset(c) for c in combinations(range(n), len(s))] for s in SETS]

    def count(chosen, k):
        if k == len(options):
            return 1
        return sum(count(chosen + [s], k + 1) for s in options[k]
                   if all(nested([s, c]) for c in chosen))

    total = 1
    for s in SETS:
        total *= comb(n, len(s))
    return count([], 0), total


def rooted_trees(n):
    out = 1
    for k in range(3, 2 * n - 2, 2):
        out *= k
    return out


assert nested(SETS)
good, total = chance()
print("nested arrangements", good, "of", total, "=", good / total, "1 in", total / good)
print("rooted trees for 6, 7, 10 species:", [rooted_trees(n) for n in (6, 7, 10)])

fig = Svg(660, 372, font=14)
Y = [92 + 38 * i for i in range(7)]
fig.text(130, 26, "Tree implied by the table", weight="bold")
fig.text(484, 26, "Characters observed", weight="bold")
# comb-shaped tree: the split k separates species k from all the later ones
tip = 238
xs = [30 + 33 * k for k in range(6)]
ys = [0] * 6
low = Y[6]
for k in range(5, -1, -1):
    ys[k] = (Y[k] + low) / 2
    low = ys[k]
for k in range(6):
    child = ys[k + 1] if k < 5 else Y[6]
    fig.line(xs[k], Y[k], xs[k], child, width=2)
    fig.line(xs[k], Y[k], tip, Y[k], width=2)
    fig.line(xs[k], child, xs[k + 1] if k < 5 else tip, child, width=2)
    if k < 5:  # character k arises on the branch leading to split k + 1
        mx = (xs[k] + xs[k + 1]) / 2
        fig.circle(mx, child, 9, fill=RED, stroke=RED)
        fig.text(mx, child + 4.6, str(k + 1), size=13, color="#ffffff", weight="bold")
fig.line(14, ys[0], xs[0], ys[0], width=2)
for i, s in enumerate(SPECIES):
    fig.text(246, Y[i] + 5, s, anchor="start")
X = [366 + 62 * j for j in range(5)]
for j, x in enumerate(X):
    a, b = SHORT[j]
    fig.text(x, 50, f"{j + 1} {a}", size=13)
    fig.text(x, 66, b, size=13)
    for i in range(7):
        on = i in SETS[j]
        fig.rect(x - 22, Y[i] - 13, 44, 26, fill=BLUE if on else "none", stroke=BLUE if on else "#b9b2a6", rx=3)
        fig.text(x, Y[i] + 5, "yes" if on else "no", size=13, color="#ffffff" if on else INK)
fig.text(330, 358, "* chorioallantoic type; the kangaroo embryo relies on a yolk-sac placenta", size=13)
fig.save(__file__)
