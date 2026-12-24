"""A cladogram of seven vertebrates with character changes, and the same tree with nodes rotated.

Used by evolutionary-biology/speciation-and-phylogeny/phylogenetic-trees.
The minimum number of changes of each character is counted on the tree with Fitch's method, the
clades of the two drawings are compared, and the count is repeated on a rival tree.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

TREE = ("lamprey", ("salmon", ("lungfish", ("frog", ("mouse", ("lizard", "pigeon"))))))
TURNED = ("lamprey", (((("mouse", ("pigeon", "lizard")), "frog"), "lungfish"), "salmon"))
RIVAL = ("lamprey", ("salmon", ("lungfish", ("frog", ("lizard", ("mouse", "pigeon"))))))
ALL = ["lamprey", "salmon", "lungfish", "frog", "mouse", "lizard", "pigeon"]
CHARS = {1: ("jaws", ALL[1:]), 2: ("bone formed within cartilage", ALL[1:]),
         3: ("one bone at the base of fin or limb", ALL[2:]), 4: ("limbs with digits", ALL[3:]),
         5: ("amnion", ALL[4:]), 6: ("diapsid skull", ALL[5:]), 7: ("uric acid as main waste", ALL[5:]),
         8: ("hair", ["mouse"]), 9: ("high, regulated body temperature", ["mouse", "pigeon"])}


def tips(t):
    return [t] if isinstance(t, str) else [x for c in t for x in tips(c)]


def clades(t):
    return set() if isinstance(t, str) else {frozenset(tips(t))}.union(*(clades(c) for c in t))


def fitch(t, have):
    """(possible states at the node, minimum number of changes below it)."""
    if isinstance(t, str):
        return {t in have}, 0
    (a, m), (b, n) = (fitch(c, have) for c in t)
    return (a & b, m + n) if a & b else (a | b, m + n + 1)


assert clades(TREE) == clades(TURNED)
for name, t in (("tree", TREE), ("rival", RIVAL)):
    s = {k: fitch(t, v[1])[1] for k, v in CHARS.items()}
    print(name, s, "total", sum(s.values()))

f = Svg(660, 418)
Y0, STEP = 62, 34


def draw(t, x, end, dx, row, marks):
    """Draw subtree t with its node at x; tips end at `end`. Returns the height of the node."""
    if isinstance(t, str):
        return row[t]
    ys = []
    for c in t:
        nx = end if isinstance(c, str) else x + dx
        y = draw(c, nx, end, dx, row, marks)
        f.line(x, y, nx, y, width=2)
        for k, (cx, num) in enumerate(marks.get(frozenset(tips(c)), [])):
            f.line(cx, y - 7, cx, y + 7, RED if num == 9 else BLUE, 3)
            f.text(cx, y - 10, str(num), size=13, color=RED if num == 9 else BLUE, weight="bold")
        ys.append(y)
    f.line(x, ys[0], x, ys[-1], width=2)
    return sum(ys) / 2


X, DX, END = 30, 46, 330
marks = {}
for num, (_, have) in CHARS.items():
    for group in ([[h] for h in have] if num == 9 else [have]):
        depth = [c for c in clades(TREE) if set(group) < c]
        start = X + DX * (len(depth) - 1)
        g = marks.setdefault(frozenset(group), [])
        g.append((start + (15 if num in (1, 6, 8) else 32 if num in (2, 7) else 23) + (22 if group == ["mouse"] and num == 9 else 0), num))
for x, end, dx, t, m, title in ((X, END, DX, TREE, marks, "Changes on the branches"),
                                (440, 575, 20, TURNED, {}, "Same tree, nodes turned")):
    row = {n: Y0 + STEP * i for i, n in enumerate(tips(t))}
    y = draw(t, x, end, dx, row, m)
    f.line(x - 14, y, x, y, width=2)
    f.text((x + end) / 2 + 20, 26, title, weight="bold")
    for n in row:
        f.text(end + 7, row[n] + 5, n, anchor="start")
for i, (num, (name, _)) in enumerate(CHARS.items()):
    cx, cy = (24, 316 + 21 * i) if i < 5 else (340, 316 + 21 * (i - 5))
    f.text(cx, cy, f"{num}  {name}" + (" (twice)" if num == 9 else ""), size=13, color=RED if num == 9 else INK, anchor="start")
f.save(__file__)
