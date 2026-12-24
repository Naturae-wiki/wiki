"""Suffix array of "banana" with common prefix lengths and the rows matching "ana".

Used by content/algorithms-and-data-structures/data-structures/suffix-arrays.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

s, p = "banana", "ana"
sa = sorted(range(len(s)), key=lambda i: s[i:])


def lcp(a, b):
    k = 0
    while k < min(len(a), len(b)) and a[k] == b[k]:
        k += 1
    return k


d = Diagram(660, 310)
for x, t in ((50, "row j"), (125, "A[j]"), (298, "suffix from A[j]"), (455, "shared, L[j]")):
    d.text(x, 25, t, bold=True)
hits = [j for j, i in enumerate(sa) if s[i:].startswith(p)]
for j, i in enumerate(sa):
    y = 48 + 40 * j
    d.text(50, y + 16, j)
    d.box(100, y, 50, 32, i, fill=PALE["blue"] if j in hits else "#ffffff")
    fills = {k: PALE["ochre"] for k in range(len(p))} if j in hits else {}
    d.cells(190, y, s[i:], fills=fills, mono=True, size=16)
    d.text(455, y + 16, lcp(s[sa[j - 1]:], s[i:]) if j else "–")
y0, y1 = 48 + 40 * hits[0], 48 + 40 * hits[-1] + 32
d.line([(515, y0), (525, y0), (525, y1), (515, y1)], color=RED)
d.text(535, (y0 + y1) / 2 - 9, "rows beginning", size=13, color=RED, anchor="start")
d.text(535, (y0 + y1) / 2 + 9, f"with {p}", size=13, color=RED, anchor="start")
d.save(__file__)
