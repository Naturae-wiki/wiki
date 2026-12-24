"""Arrow diagrams of an injective, a surjective and a bijective function.
Used by content/discrete-mathematics/logic-and-proof/sets-relations-and-functions.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

maps = [("(a) injective only", {1: "y", 2: "x"}, "xyz"),
        ("(b) surjective only", {1: "x", 2: "x", 3: "y"}, "xy"),
        ("(c) bijective", {1: "y", 2: "z", 3: "x"}, "xyz")]
d = Diagram(690, 290)
def ys(n):
    return [140 + (i - (n - 1) / 2) * 56 for i in range(n)]
for k, (title, f, B) in enumerate(maps):
    xa, xb = 55 + k * 235, 165 + k * 235
    d.text((xa + xb) / 2, 16, title, bold=True)
    A = list(f)
    pa, pb = dict(zip(A, ys(len(A)))), dict(zip(B, ys(len(B))))
    d.box(xa - 28, 48, 56, 184, fill=PALE["blue"], stroke=BLUE, r=28)
    d.box(xb - 28, 48, 56, 184, fill=PALE["ochre"], stroke=OCHRE, r=28)
    for a in A:
        d.node(xa, pa[a], a, r=15)
    for b in B:
        n = list(f.values()).count(b)
        d.node(xb, pb[b], b, r=15, stroke=INK if n == 1 else RED, lw=1.5 if n == 1 else 3)
        d.text(xb + 34, pb[b], f"×{n}", size=13, anchor="start", color=INK if n == 1 else RED)
    for a in A:
        d.edge((xa, pa[a]), (xb, pb[f[a]]), r=16, arrow=True)
    d.shapes += d.lines  # arrows above the coloured sets
    d.lines = []
d.text(345, 266, "×n: number of arrows that arrive; red rings mark points where it is not 1", size=13)
d.save(__file__)
