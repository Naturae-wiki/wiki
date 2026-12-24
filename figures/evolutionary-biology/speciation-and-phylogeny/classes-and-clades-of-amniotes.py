"""Five groups of living amniotes: the tree, the traditional classes and the clades read off the tree.

Used by evolutionary-biology/speciation-and-phylogeny/biological-classification.
The clades are computed from the nested tuple TREE, and each group drawn is tested against them.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

TREE = ("mammals", ("lizards, snakes", ("turtles", ("crocodilians", "birds"))))
Y0, STEP = 92, 40


def tips(t):
    return [t] if isinstance(t, str) else [x for c in t for x in tips(c)]


def clades(t):
    return [] if isinstance(t, str) else [frozenset(tips(t))] + [k for c in t for k in clades(c)]


ORDER, CLADES = tips(TREE), clades(TREE)
ROW = {n: Y0 + STEP * i for i, n in enumerate(ORDER)}
f = Svg(660, 326)


def draw(t, x):
    """Draw the subtree t with its node at x; return its height on the page."""
    if isinstance(t, str):
        f.line(x, ROW[t], 160, ROW[t], width=2)
        return ROW[t]
    ys = []
    for c in t:
        nx = x if isinstance(c, str) else x + 34
        y = draw(c, nx)
        if nx != x:
            f.line(x, y, nx, y, width=2)
        ys.append(y)
    f.line(x, ys[0], x, ys[-1], width=2)
    f.circle(x, sum(ys) / 2, 4, fill=INK)
    return sum(ys) / 2


root = draw(TREE, 34)
f.line(14, root, 34, root, width=2)
for n in ORDER:
    f.text(168, ROW[n] + 5, n, anchor="start")


def group(x, members, label, color, dash=None):
    """A bar beside the rows of the members, dashed when the group is not a clade."""
    is_clade = frozenset(members) in CLADES
    assert is_clade == (dash is None), label
    f.rect(x, ROW[members[0]] - 15, 22, ROW[members[-1]] - ROW[members[0]] + 30, stroke=color, width=2, rx=5) if is_clade else \
        f.raw(f'<rect x="{x}" y="{ROW[members[0]] - 15}" width="22" height="{ROW[members[-1]] - ROW[members[0]] + 30}" '
              f'rx="5" fill="none" stroke="{color}" stroke-width="2" stroke-dasharray="{dash}"/>')
    ym = (ROW[members[0]] + ROW[members[-1]]) / 2
    f.text(x + 30, ym + 5, label, color=color, anchor="start", size=13)


f.text(90, 28, "Tree", weight="bold")
f.text(350, 28, "Traditional classes", weight="bold")
f.text(545, 28, "Clades", weight="bold")
f.rect(290, ROW["mammals"] - 15, 22, 30, stroke=BLUE, width=2, rx=5)
f.text(320, ROW["mammals"] + 5, "Mammalia", color=BLUE, anchor="start", size=13)
group(290, ORDER[1:4], "“Reptilia”", RED, "5 4")
f.text(320, ROW["turtles"] + 23, "without birds", color=RED, anchor="start", size=13)
f.rect(290, ROW["birds"] - 15, 22, 30, stroke=BLUE, width=2, rx=5)
f.text(320, ROW["birds"] + 5, "Aves", color=BLUE, anchor="start", size=13)
for x, k, name, ly in ((440, 0, "Amniota", "mammals"), (474, 1, "Sauropsida", "lizards, snakes"), (508, 3, "Archosauria", "birds")):
    m = ORDER[k:]
    assert frozenset(m) in CLADES
    f.rect(x, ROW[m[0]] - 15, 22, ROW[m[-1]] - ROW[m[0]] + 30, stroke=GREEN, width=2, rx=5)
    f.text(x + 30, ROW[ly] + 5 if k < 3 else ROW["crocodilians"] + 25, name, color=GREEN, anchor="start", size=13)
f.text(330, 298, "Solid outline: ancestor and all its descendants. Dashed outline: a descendant is left out.", size=13)
f.save(__file__)
n = len(ORDER)
print(len(CLADES), "clades out of", 2**n - 1 - n, "possible groups of two or more")
