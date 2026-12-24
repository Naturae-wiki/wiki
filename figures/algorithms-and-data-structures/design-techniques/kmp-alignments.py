"""Alignments of the pattern ababc tried by Knuth-Morris-Pratt in the text ababdabababc, computed by
running the algorithm. Used by algorithms-and-data-structures/design-techniques/string-matching."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, GREEN, GREY, PALE

P, T = "ababc", "ababdabababc"
m = len(P)
pi = [max(k for k in range(i + 1) if P[:k] == P[i + 1 - k:i + 1]) for i in range(m)]
rows = []   # (shift, skipped prefix, positions compared equal, position compared unequal or None)
j, i, start, eq = 0, 0, 0, []
while i < len(T):
    if P[j] == T[i]:
        eq.append(j)
        i, j = i + 1, j + 1
        if j == m:
            rows.append((i - m, start, eq, None))
            j = start = pi[j - 1]
            eq = []
    else:
        rows.append((i - j, start, eq, j))
        if j == 0:
            i += 1
        else:
            j = pi[j - 1]
        start, eq = j, []
W, X, Y = 38, 120, 36
d = Diagram(X + W * len(T) + 130, Y + 48 + 42 * len(rows) + 44)
d.text(X - 14, 16, "position", size=13, anchor="end", color=GREY)
for k in range(len(T)):
    d.text(X + W * (k + .5), 16, k, size=13, color=GREY)
d.text(X - 14, Y + 15, "text", anchor="end", bold=True)
d.cells(X, Y - 1, T, w=W, h=32, fills={k: PALE["grey"] for k in range(len(T))}, size=16)
for r, (s, known, eq, bad) in enumerate(rows):
    y = Y + 48 + 42 * r
    d.text(X - 14, y + 16, f"shift {s}", anchor="end")
    for k, c in enumerate(P):
        x = X + W * (s + k)
        if k == bad:
            d.box(x, y, W, 32, c, fill=PALE["red"], stroke=RED, lw=3, size=16, bold=True)
        elif k in eq:
            d.box(x, y, W, 32, c, fill=PALE["green"], size=16)
        elif k < known:
            d.box(x, y, W, 32, c, dash="4 3", size=16)
        else:
            d.box(x, y, W, 32, c, stroke="#cfc9c1", size=16, color=GREY)
    n = len(eq) + (bad is not None)
    d.text(X + W * len(T) + 14, y + 16, f"{n} comparison" + "s" * (n != 1), size=13, anchor="start")
y = Y + 48 + 42 * len(rows) + 14
for x, lab, kw in ((40, "equal", dict(fill=PALE["green"])), (150, "different", dict(fill=PALE["red"], stroke=RED, lw=3)),
                   (285, "known, not compared", dict(dash="4 3")), (490, "not reached", dict(stroke="#cfc9c1"))):
    d.box(x, y, 20, 18, **kw)
    d.text(x + 28, y + 9, lab, size=13, anchor="start")
d.save(__file__)
print(pi, rows, sum(len(e) + (b is not None) for _, _, e, b in rows))
