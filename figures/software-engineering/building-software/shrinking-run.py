"""Successive failing inputs while shrinking a run-length round-trip counterexample, computed.
Used by software-engineering/building-software/property-based-testing-and-fuzzing."""
import sys
from itertools import groupby
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE


def fails(s):
    return any(len(list(g)) >= 10 for _, g in groupby(s))  # a two-digit count breaks the decoder


def shrink(s):
    for size in (8, 4, 2, 1):
        for i in range(len(s) - size + 1):
            t = s[:i] + s[i + size:]
            if fails(t):
                return [s] + shrink(t)
    return [s]


rows = shrink("aaaaabaabaabaaabbaabaaaaaaaaaabb")
d = Diagram(740, 45 + 48 * len(rows))
d.text(20, 20, "length", size=13, anchor="start")
d.text(85, 20, "failing input", size=13, anchor="start")
for k, s in enumerate(rows):
    y, pos, fills = 38 + 48 * k, 0, {}
    for _, g in groupby(s):
        n = len(list(g))
        if n >= 10:
            fills.update({i: PALE["ochre"] for i in range(pos, pos + n)})
        pos += n
    d.text(42, y + 13, len(s), bold=True)
    d.cells(85, y, s, w=20, h=26, fills=fills)
d.save(__file__)
