"""Random X inactivation: clonal patches, and the spread of the mosaic for few or many founders.

Left: schematic lineage of eight cells. Right: binomial probability density of the fraction of cells with the
maternal X active, for 8 and 64 founder cells, scaled as probability times n so that both have equal area.
Used by genetics/gene-regulation-and-epigenetics/x-chromosome-inactivation.
"""
import sys
from math import comb
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

P = lambda n, k: comb(n, k) / 2**n
f = Svg(660, 330, font=13)
f.text(165, 24, "(a) Choice, then inheritance", 14, weight="bold")
choice = "MPPMPMMP"
X = lambda i: 44 + 36 * i
f.text(30, 50, "both X active", anchor="start")
f.text(30, 124, "one X silenced at random in each cell", anchor="start")
f.text(30, 206, "divisions: daughters keep the choice", anchor="start")
for i, c in enumerate(choice):
    f.circle(X(i), 74, 14, fill="#ffffff")
    f.text(X(i), 79, "MP", 13)
    f.arrow(X(i), 91, X(i), 109)
    f.circle(X(i), 146, 14, fill=BLUE if c == "M" else "#ffffff", stroke=BLUE)
    f.text(X(i), 151, c, weight="bold", color="#ffffff" if c == "M" else BLUE)
    f.arrow(X(i), 163, X(i), 191)
    f.rect(X(i) - 18, 216, 36, 48, fill=BLUE if c == "M" else "#ffffff", stroke=BLUE, width=1)
    grid = "".join(f"M{X(i) - 18 + 12 * q},216v48" for q in (1, 2)) + "".join(f"M{X(i) - 18},{216 + 12 * q}h36" for q in (1, 2, 3))
    f.raw(f'<path d="{grid}" stroke="{"#ffffff" if c == "M" else BLUE}" stroke-width="0.8" fill="none"/>')
f.rect(40, 280, 14, 14, fill=BLUE, stroke=BLUE)
f.text(60, 292, "maternal X active", anchor="start")
f.rect(184, 280, 14, 14, fill="#ffffff", stroke=BLUE)
f.text(204, 292, "paternal X active", anchor="start")

f.text(510, 24, "(b) Spread of the mosaic", 14, weight="bold")
U = lambda v: 390 + 240 * v
V = lambda d: 250 - 27 * d
w = 240 / 8
for k in range(9):
    f.rect(U(k / 8) - w / 2, V(8 * P(8, k)), w, 250 - V(8 * P(8, k)), fill="#ecd0c9", stroke=RED, width=1.2)
f.path([(U(k / 64), V(64 * P(64, k))) for k in range(65)], BLUE, 2.4)
f.line(372, 250, 650, 250)
for v in (0, 0.25, 0.5, 0.75, 1):
    f.line(U(v), 250, U(v), 255)
    f.text(U(v), 271, f"{v:g}")
f.text(510, 293, "fraction of cells with the maternal X active")
f.text(545, 80, "64 founders", color=BLUE, anchor="start")
f.text(576, 176, "8 founders", color=RED, anchor="start")
f.text(372, 50, "relative probability", anchor="start")
if __name__ == "__main__":
    f.save(__file__)
    for n in (8, 16, 64):
        lo = sum(P(n, k) for k in range(n + 1) if 5 * k <= n)
        print(n, .5 / n**.5, "P(<=20% one side)", lo, "either", 2 * lo, [k for k in range(n+1) if 5*k<=n][-1])
