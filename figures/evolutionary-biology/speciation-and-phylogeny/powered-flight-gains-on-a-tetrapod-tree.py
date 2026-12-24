"""Powered flight on a tree of nine tetrapods; the minimum number of changes is found by exhaustive search.

Used by evolutionary-biology/speciation-and-phylogeny/convergent-evolution.
"""
from itertools import product
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

TREE = ("Frog", (("Mouse", "Bat"), ("Lizard", ("Crocodile", ("Pterosaur", ("Triceratops", ("Apatosaurus", "Pigeon")))))))
FLY = {"Bat", "Pterosaur", "Pigeon"}
tips, edges, n = [], [], 0


def walk(t):
    global n
    if isinstance(t, str):
        tips.append(t)
        return t
    me = n
    n += 1
    for c in t:
        edges.append((me, walk(c)))
    return me


walk(TREE)
best = min(sum(s[a] != (s[b] if isinstance(b, int) else b in FLY) for a, b in edges)
           for s in product((False, True), repeat=n))
assert best == 3
single = 1 + sum(t not in FLY and t != "Frog" for t in tips)  # one gain in the amniote ancestor
assert single == 6

fig = Svg(660, 390)
Y = {t: 50 + 34 * i for i, t in enumerate(tips)}


def draw(t, depth):
    """Draw the subtree and return the x and y of its node."""
    x = 60 + 48 * depth
    if isinstance(t, str):
        return None, Y[t]
    ends = [(c, *draw(c, depth + 1)) for c in t]
    for c, cx, cy in ends:
        fig.line(x, cy, 460 if cx is None else cx, cy, width=2)
        if c in FLY:
            fig.line(436, cy - 9, 436, cy + 9, RED, 5)
            fig.text(422, cy - 5, str([s for s in tips if s in FLY].index(c) + 1), 14, RED, weight="bold")
    fig.line(x, ends[0][2], x, ends[-1][2], width=2)
    return x, sum(e[2] for e in ends) / len(ends)


draw(TREE, 0)
for t in tips:
    fly = t in FLY
    if t != "Frog":
        fig.circle(474, Y[t], 6, RED if fly else "none", RED if fly else INK)
    fig.text(490, Y[t] + 5, t, 15, anchor="start", italic=t in ("Triceratops", "Apatosaurus"))
fig.text(60, 24, "Powered flight: gains needed on this tree", 15, anchor="start", weight="bold")
fig.text(60, 354, f"Three separate gains: {best} changes", 14, RED, "start")
fig.text(60, 376, f"One gain in the ancestor of all amniotes, then {single - 1} losses: {single} changes", 14, anchor="start")
fig.save(__file__)
