"""The numbers 1 to 30 placed by divisibility by 2, 3 and 5.
Used by discrete-mathematics/combinatorics/inclusion-exclusion-and-pigeonhole."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(640, 430)
d.box(20, 20, 600, 390)
R = 122
for x, y, c in ((250, 155, BLUE), (390, 155, RED), (320, 275, GREEN)):
    d.node(x, y, r=R, fill="none", stroke=c, lw=2.5)
d.text(100, 60, "multiples of 2", color=BLUE, bold=True)
d.text(548, 60, "multiples of 3", color=RED, bold=True)
d.text(520, 345, "multiples of 5", color=GREEN, bold=True)
# region (divisible by 2, by 3, by 5): centre and numbers per row
place = {(1, 0, 0): (194, 135, 3), (0, 1, 0): (446, 135, 2), (0, 0, 1): (320, 345, 2), (1, 1, 0): (320, 115, 2),
         (1, 0, 1): (240, 226, 1), (0, 1, 1): (400, 226, 1), (1, 1, 1): (320, 197, 1), (0, 0, 0): (90, 335, 4)}
for key, (x, y, per) in place.items():
    nums = [n for n in range(1, 31) if tuple(int(n % p == 0) for p in (2, 3, 5)) == key]
    rows = [nums[i:i + per] for i in range(0, len(nums), per)]
    for i, row in enumerate(rows):
        d.text(x, y + (i - (len(rows) - 1) / 2) * 20, ", ".join(map(str, row)), size=15, bold=key == (1, 1, 1))
d.text(90, 300, "none of them:", size=13)
d.save(__file__)
