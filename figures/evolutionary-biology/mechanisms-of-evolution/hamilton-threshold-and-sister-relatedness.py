"""Left: threshold b/c = 1/r of Hamilton's rule. Right: relatedness between sisters in a haplodiploid
colony, 1/4 + 1/(2n), for a queen mated with n males.
Used by evolutionary-biology/mechanisms-of-evolution/kin-selection."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

f = Svg(660, 330)
X = lambda r: 60 + 250 * r
Y = lambda v: 270 - 21 * v
f.text(185, 24, "Benefit needed for each unit of cost", 14, weight="bold")
f.line(60, 60, 60, 270)
f.line(60, 270, 310, 270)
for r in (0, 0.25, 0.5, 0.75, 1):
    f.line(X(r), 270, X(r), 275)
    f.text(X(r), 291, f"{r:g}", 13)
for v in (0, 2, 4, 6, 8, 10):
    f.line(55, Y(v), 60, Y(v))
    f.text(50, Y(v) + 4, str(v), 13, anchor="end")
f.text(185, 316, "relatedness r", 13)
f.text(14, 46, "b/c", 13, anchor="start")
f.path([(X(r), Y(1 / r)) for r in (0.1 + 0.9 * i / 80 for i in range(81))], RED, 2.4)
for r, lab in ((0.125, "cousins"), (0.25, "half siblings"), (0.5, "full siblings")):
    f.circle(X(r), Y(1 / r), 4.5, fill=INK)
    f.text(X(r) + 10, Y(1 / r) - 5, lab, 13, anchor="start")
f.text(235, 130, "helping spreads", 13, GREEN, italic=True)
f.text(112, 259, "helping declines", 13, RED, italic=True)

U = lambda n: 400 + 24 * (n - 1) + 12
V = lambda r: 270 - 262 * r
f.text(515, 24, "Sisters in a haplodiploid colony", 14, weight="bold")
f.line(396, 60, 396, 270)
f.line(396, 270, 645, 270)
for r in (0, 0.25, 0.5, 0.75):
    f.line(391, V(r), 396, V(r))
    f.text(386, V(r) + 4, f"{r:g}", 13, anchor="end")
f.text(352, 46, "r to a sister", 13, anchor="start")
f.line(396, V(0.5), 645, V(0.5), BLUE, 1.5, "7 4")
f.text(645, V(0.5) - 8, "own daughter: 0.5", 13, BLUE, "end")
for n in range(1, 11):
    r = 0.25 + 1 / (2 * n)
    f.line(U(n), 270, U(n), V(r) + 5, INK, 1.2)
    f.circle(U(n), V(r), 4.5, fill=INK)
    f.text(U(n), 291, str(n), 13)
f.text(520, 316, "males mated with the queen", 13)
f.save(__file__)
