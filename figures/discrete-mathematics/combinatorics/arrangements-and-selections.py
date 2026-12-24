"""The 24 ordered selections of 3 letters out of A, B, C, D, grouped by the set they use.
Used by discrete-mathematics/combinatorics/permutations-and-combinations."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

from itertools import combinations, permutations

d = Diagram(640, 300)
for i, chosen in enumerate(combinations("ABCD", 3)):
    x = 130 + i * 125
    d.box(x, 40, 110, 200, fill=PALE["blue"], r=6)
    d.text(x + 55, 22, "{" + ", ".join(chosen) + "}", size=15, bold=True)
    for j, order in enumerate(permutations(chosen)):
        d.text(x + 55, 62 + j * 31, " ".join(order), size=15, mono=True)
d.text(112, 22, "selection", anchor="end")
d.text(112, 130, "its 3! = 6", anchor="end")
d.text(112, 150, "orderings", anchor="end")
d.text(372, 270, "4 columns × 6 rows = 24 ordered selections", size=15)
d.save(__file__)
