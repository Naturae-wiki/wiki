"""Four autonomous systems and the path announcements for one prefix, following the usual customer, peer and
provider rules. Used by computer-networks/internet-protocols/routing."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, GREY, RED, BLUE, PALE

d = Diagram(720, 330)
P = {1: (360, 50), 2: (180, 165), 3: (540, 165), 4: (180, 280)}
role = {1: "provider of 2 and 3", 2: "provider of 4", 3: "", 4: "origin of the prefix"}


def between(a, b, off, color, label, lx, ly, dash=None, anchor="middle"):
    (x0, y0), (x1, y1) = P[a], P[b]
    L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5
    nx, ny = (y1 - y0) / L * off, -(x1 - x0) / L * off
    t0, t1 = {(1, 3): (.25, .75), (2, 1): (.25, .75)}.get((a, b), (.2, .8))
    if a == 4 or b == 4:
        t0, t1 = .24, .76
    d.line([(x0 + (x1 - x0) * t0 + nx, y0 + (y1 - y0) * t0 + ny),
            (x0 + (x1 - x0) * t1 + nx, y0 + (y1 - y0) * t1 + ny)], color=color, lw=2.5, arrow=True, dash=dash)
    d.text(lx, ly, label, color=color, size=14, bold=True, anchor=anchor)


for n, (x, y) in P.items():
    d.box(x - 60, y - 26, 120, 52, f"AS {n}", fill=PALE["ochre" if n == 4 else "blue"], bold=True, r=8, size=16)
between(4, 2, 0, BLUE, "path (4)", 194, 223, anchor="start")
between(2, 1, 0, BLUE, "path (2, 4)", 222, 96, anchor="end")
between(1, 3, 0, BLUE, "path (1, 2, 4)", 486, 96, anchor="start")
between(2, 3, 0, BLUE, "path (2, 4)", 360, 150)
d.text(540, 215, "chooses (2, 4), from its peer", size=13)
d.text(540, 235, "keeps (1, 2, 4) as a reserve", size=13)
d.text(360, 185, "AS 2 and AS 3 are peers", size=12, color=GREY)
d.text(255, 280, "announces 198.51.100.0/24", size=13, anchor="start")
d.text(360, 12, "provider of AS 2 and AS 3", size=12, color=GREY)
d.text(108, 165, "provider\nof AS 4".replace("\n", " "), size=12, color=GREY, anchor="end")
d.save(__file__)
