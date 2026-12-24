"""Seven intervals on a time axis, scanned by finishing time, with those the greedy rule keeps (computed).
Used by algorithms-and-data-structures/design-techniques/greedy-algorithms."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

REQ = [("A", 1, 4), ("B", 3, 5), ("C", 0, 6), ("D", 5, 7), ("E", 3, 9), ("F", 6, 10), ("G", 8, 11)]
d = Diagram(700, 340)
X = lambda t: 60 + 44 * t
free = 0
for i, (n, s, f) in enumerate(sorted(REQ, key=lambda r: r[2])):
    y = 30 + 36 * i
    keep = s >= free
    d.text(30, y + 12, n, bold=True)
    d.box(X(s), y, X(f) - X(s), 24, f"{s} to {f}", fill=PALE["green"] if keep else "#ffffff",
          stroke=INK if keep else GREY, lw=2.2 if keep else 1.2, dash=None if keep else "5 4", size=13)
    if keep:
        free = f
        d.line([(X(f), y + 24), (X(f), 290)], color=GREEN, dash="3 4", lw=1.2)
        d.text(560, y + 12, "kept", anchor="start", size=13, bold=True)
    else:
        d.text(560, y + 12, f"starts before {free}", anchor="start", size=13)
d.line([(X(0), 290), (X(11) + 10, 290)], arrow=True)
for t in range(12):
    d.line([(X(t), 290), (X(t), 295)])
    d.text(X(t), 306, t, size=12)
d.text(X(5.5), 328, "time", size=13)
d.save(__file__)
