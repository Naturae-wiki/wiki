"""Evaluation tree of: exists x, for all y, exists z, (x or y) and (not y or z) and (not x or y or not z).
Values are computed; the thick path is the memory of the recursion while it works on one leaf.
Used by theory-of-computation/computational-complexity/polynomial-space."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, GREY, PALE, RED

Q = "EAE"
NOW = (1, 0, 0)  # the leaf under evaluation


def phi(x, y, z):
    return int((x or y) and (not y or z) and (not x or y or not z))


def value(v):
    if len(v) == 3:
        return phi(*v)
    return (max if Q[len(v)] == "E" else min)(value(v + (b,)) for b in (0, 1))


def pos(v):
    n = int("".join(map(str, v)) or "0", 2)
    return 170 + 520 * (n + .5) / 2 ** len(v), 40 + 86 * len(v)


d = Diagram(720, 370)
rows = ["there is x (or)", "for all y (and)", "there is z (or)", "value of formula"]
for k, s in enumerate(rows):
    d.text(16, 40 + 86 * k, s, size=13, color=GREY, anchor="start")
for k in range(4):
    for n in range(2 ** k):
        v = tuple(int(c) for c in format(n, f"0{k}b")) if k else ()
        x, y = pos(v)
        on = NOW[:k] == v
        if k:
            px, py = pos(v[:-1])
            d.edge((px, py), (x, y), r=17, lw=4 if on else 1.3, color=RED if on else GREY)
            s = -1 if v[-1] == 0 else 1
            d.text((px + x) / 2 + s * (18 if k < 3 else 15), (py + y) / 2 - 4, f"{'xyz'[k - 1]}={v[-1]}", size=12,
                   anchor="end" if s < 0 else "start") if k < 3 else d.text(x + s * 6, y - 30, f"z={v[-1]}", size=12, anchor="end" if s < 0 else "start")
        t = value(v)
        if k < 3:
            d.node(x, y, t, r=17, fill=PALE["green"] if t else "#ffffff", lw=4 if on else 1.5, stroke=RED if on else "#2b2724")
        else:
            d.box(x - 17, y - 15, 34, 30, t, fill=PALE["green"] if t else "#ffffff", lw=4 if on else 1.5, stroke=RED if on else "#2b2724")
d.text(430, 348, "1 = true, 0 = false. Thick: the nodes in memory while the leaf x=1, y=0, z=0 is evaluated.", size=12)
d.save(__file__)
