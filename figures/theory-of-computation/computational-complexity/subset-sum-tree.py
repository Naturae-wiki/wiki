"""The 16 candidate subsets of {3, 5, 6, 10} as a tree of yes/no choices, with the sums at the
leaves and the path to the target 14 marked, all computed.
Used by theory-of-computation/computational-complexity/p-and-np."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, GREY, PALE

S, T = [3, 5, 6, 10], 14
n = len(S)
sums = [sum(s for i, s in enumerate(S) if leaf >> (n - 1 - i) & 1 == 0) for leaf in range(2 ** n)]
good = [k for k, v in enumerate(sums) if v == T]
print(sums, good)
assert len(good) == 1
d = Diagram(780, 380)
X0, W, Y0, H = 104, 41.5, 40, 66
pos = lambda depth, k: (X0 + W * ((k + .5) * 2 ** (n - depth) - .5), Y0 + depth * H)
on = lambda depth, k: good[0] >> (n - depth) == k
for depth in range(n):
    d.text(14, Y0 + (depth + .5) * H, f"take {S[depth]}?", size=13, anchor="start")
    for k in range(2 ** depth):
        for c in (0, 1):
            hit = on(depth + 1, 2 * k + c)
            a, b = pos(depth, k), pos(depth + 1, 2 * k + c)
            d.line([a, b], color=RED if hit else GREY, lw=4 if hit else 1.2)
            if hit:
                d.text((a[0] + b[0]) / 2 + (-16 if c == 0 else 16), (a[1] + b[1]) / 2 - 8,
                       "yes" if c == 0 else "no", size=13, bold=True, color=RED)
        x, y = pos(depth, k)
        d.node(x, y, r=5, fill=RED if on(depth, k) else "#ffffff", stroke=RED if on(depth, k) else INK)
d.text(14, Y0 + n * H + 6, "sum", size=13, anchor="start")
for k, v in enumerate(sums):
    x, y = pos(n, k)
    hit = k == good[0]
    d.box(x - 16, y - 8, 32, 28, v, fill=PALE["ochre"] if hit else "#ffffff", lw=3 if hit else 1.2, bold=hit)
d.text(400, 352, "left branch: yes; right branch: no; target: 14", size=13)
d.save(__file__)
