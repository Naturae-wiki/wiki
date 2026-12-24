"""Communication matrix of equality on two-bit inputs, cut into the rectangles of a protocol that compares
the high bits first. Used by theory-of-computation/computational-complexity/communication-complexity."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, PALE

def run(x, y):
    """Transcript of the protocol: high bit, Bob's verdict, low bit, Bob's verdict."""
    t = f"{x >> 1}" + ("1" if x >> 1 == y >> 1 else "0")
    return t if t[1] == "0" else t + f"{x & 1}" + ("1" if x == y else "0")


d = Diagram(640, 340)
x0, y0, c = 110, 70, 58
d.text(x0 + 2 * c, 20, "Bob's input y", bold=True)
d.text(14, y0 + 2 * c, "Alice's x", bold=True, anchor="start")
groups = {}
for x in range(4):
    d.text(x0 + x * c + c / 2, y0 - 18, f"{x:02b}")
    d.text(x0 - 14, y0 + x * c + c / 2, f"{x:02b}")
    for y in range(4):
        groups.setdefault(run(x, y), []).append((x, y))
        d.text(x0 + y * c + c / 2, y0 + x * c + c / 2, int(x == y), size=17, bold=x == y)
for t, g in groups.items():
    xs, ys = [a for a, _ in g], [b for _, b in g]
    assert len(g) == len(set(xs)) * len(set(ys))
    w, h = (max(ys) - min(ys) + 1) * c, (max(xs) - min(xs) + 1) * c
    d.box(x0 + min(ys) * c + 3, y0 + min(xs) * c + 3, w - 6, h - 6, lw=2,
          fill=PALE["green"] if t[-1] == "1" else PALE["grey"])
d.text(390, 60, "transcript", bold=True, anchor="start")
d.text(500, 60, "inputs (x, y)", bold=True, anchor="start")
for i, (t, g) in enumerate(sorted(groups.items())):
    d.text(390, 86 + 24 * i, t, anchor="start", mono=True)
    d.text(500, 86 + 24 * i, "4 pairs" if len(g) == 4 else f"{g[0][0]:02b}, {g[0][1]:02b}", anchor="start")
d.save(__file__)
