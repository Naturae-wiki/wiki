"""Two schedules of a transfer and an interest payment with their conflicts and precedence graphs,
computed from the schedules. Used by databases/database-systems/concurrency-control."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, GREEN, PALE

FILL = {"A": PALE["blue"], "B": PALE["ochre"]}
COL = {"A": BLUE, "B": OCHRE}
d = Diagram(800, 430)
for k, (title, order) in enumerate([("serialisable", "1A 2A 1B 2B"), ("not serialisable", "1A 2A 2B 1B")]):
    y0 = 30 + k * 210
    d.text(8, y0, title, bold=True, size=15, anchor="start", color=RED if k else GREEN)
    for t in "12":
        y = y0 + 45 + (int(t) - 1) * 90
        d.text(8, y, "T" + t, bold=True, size=15, anchor="start")
        d.line([(40, y), (560, y)], color="#8a837c", lw=1)
    blocks = [(a[0], a[1], 60 + i * 125) for i, a in enumerate(order.split())]
    arrows = set()
    for t, item, x in blocks:
        y = y0 + 45 + (int(t) - 1) * 90
        d.box(x, y - 16, 112, 32, f"r{t}({item})  w{t}({item})", fill=FILL[item], size=14)
    for i, (t, item, x) in enumerate(blocks):
        for u, item2, x2 in blocks[i + 1:]:
            if item2 == item and u != t:
                arrows.add((t, u, item))
                s = 1 if t == "1" else -1
                ya, yb = y0 + 90 - 29 * s, y0 + 90 + 29 * s
                xa, xb = x + 66, x2 + 46
                d.line([(xa, ya), (xb, yb)], color=COL[item], lw=2.2, arrow=True, dash="6 3" if item == "B" else None)
                d.text((xa + xb) / 2 + 12 * s + (6 if s > 0 else 30), y0 + (82 if s > 0 else 100), f"on {item}", color=COL[item], anchor="start", size=13)
    a, b = (640, y0 + 90), (750, y0 + 90)
    d.node(*a, "T1", r=20, bold=True); d.node(*b, "T2", r=20, bold=True)
    d.text(695, y0 + 20, "precedence graph", size=13)
    for p, q, s in [("1", "2", (a, b)), ("2", "1", (b, a))]:
        items = sorted(i for t, u, i in arrows if (t, u) == (p, q))
        if items:
            d.edge(*s, " and ".join(items), r=20, bend=22, arrow=True, lw=2)
d.text(300, 415, "time runs from left to right; arrows join conflicting actions on the same account", size=13)
d.save(__file__)
