"""Rounds of the lower bound search for 30 in ten sorted values (ranges computed by the algorithm).
Used by algorithms-and-data-structures/searching-and-sorting/binary-search."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

a, x = [3, 8, 12, 12, 20, 27, 31, 45, 52, 60], 30
rows, lo, hi = [], 0, len(a)
while lo < hi:
    mid = (lo + hi) // 2
    rows.append((lo, hi, mid))
    lo, hi = (mid + 1, hi) if a[mid] < x else (lo, mid)
rows.append((lo, hi, None))
d = Diagram(740, 60 + 62 * len(rows))
X, W, H = 130, 40, 32
for i in range(len(a) + 1):
    d.text(X + (i + .5) * W, 20, i, size=12, color=GREY)
d.text(X - 14, 20, "index", size=12, color=GREY, anchor="end")
for r, (lo, hi, mid) in enumerate(rows):
    y = 36 + 62 * r
    d.text(16, y + 9, f"round {r + 1}" if mid is not None else "end", size=14, bold=True, anchor="start")
    d.text(16, y + 27, f"lo {lo}, hi {hi}", size=13, anchor="start")
    for i, v in enumerate(a):
        inside = lo <= i < hi
        fill = PALE["ochre"] if i == mid else "#ffffff" if inside else PALE["blue"] if i < lo else PALE["red"]
        d.box(X + i * W, y, W, H, v, fill=fill, lw=3 if i == mid else 1.5)
    if lo > 0:
        d.text(X + lo * W / 2, y + H + 11, "< 30", size=12, color=BLUE)
    if hi < len(a):
        d.text(X + (hi + len(a)) * W / 2, y + H + 11, "≥ 30", size=12, color=RED)
    if mid is not None:
        s = f"{a[mid]} < 30: lo = {mid + 1}" if a[mid] < x else f"{a[mid]} ≥ 30: hi = {mid}"
    else:
        s = f"answer {lo}"
    d.text(X + len(a) * W + 28, y + H / 2, s, size=14, anchor="start")
d.save(__file__)
