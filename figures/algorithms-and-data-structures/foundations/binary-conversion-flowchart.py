"""Flowchart of binary conversion by repeated halving, with the computed trace for n = 13.
Used by algorithms-and-data-structures/foundations/algorithms."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, PALE

d = Diagram(700, 350)
cx = 150
d.box(cx - 85, 14, 170, 40, "input n\ndigits = empty", r=14, size=13, fill=PALE["grey"])
d.line([(cx, 54), (cx, 84)], arrow=True)
d.line([(cx, 84), (cx + 60, 119), (cx, 154), (cx - 60, 119), (cx, 84)])
d.text(cx, 119, "n > 0 ?")
d.line([(cx, 154), (cx, 188)], arrow=True)
d.text(cx + 10, 170, "yes", size=13, anchor="start")
d.box(cx - 95, 188, 190, 40, "put n mod 2\nin front of digits", size=13, fill=PALE["blue"])
d.line([(cx, 228), (cx, 256)], arrow=True)
d.box(cx - 95, 256, 190, 34, "n = floor(n / 2)", size=13, fill=PALE["blue"])
d.line([(cx, 290), (cx, 318), (24, 318), (24, 119), (cx - 60, 119)], arrow=True)
d.line([(cx + 60, 119), (264, 119)], arrow=True)
d.text(235, 107, "no", size=13)
d.box(264, 99, 84, 40, "output\ndigits", r=14, size=13, fill=PALE["grey"])

n, digits, rows, k = 13, "", [], 1
while True:
    if n == 0:
        rows.append((k, n, "no", "", digits))
        break
    digits = str(n % 2) + digits
    rows.append((k, n, "yes", n % 2, digits))
    n, k = n // 2, k + 1
xs, ws = [380, 430, 480, 548, 616], [50, 50, 68, 68, 70]
for x, w, h in zip(xs, ws, ("test", "n", "n > 0 ?", "digit", "digits")):
    d.text(x + w / 2, 80, h, size=13, bold=True)
for i, row in enumerate(rows):
    for x, w, v in zip(xs, ws, row):
        d.box(x, 96 + 36 * i, w, 36, v, lw=0.8, fill=PALE["grey"] if row[2] == "no" else "#ffffff")
d.save(__file__)
