"""Eight sales as rows and as run-length encoded columns; the rows for desks in Italy are computed from the runs.
Used by databases/database-systems/column-stores-and-data-warehouses."""
import sys
from itertools import groupby
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

T = [("FR", "lamp", 30), ("FR", "lamp", 25), ("FR", "desk", 90), ("IT", "lamp", 20),
     ("IT", "lamp", 35), ("IT", "desk", 80), ("IT", "desk", 95), ("IT", "desk", 85)]
hit = [i for i, r in enumerate(T) if r[:2] == ("IT", "desk")]
d = Diagram(780, 390)
H, Y = 34, 66
d.text(150, 20, "stored by row", bold=True)
d.text(560, 20, "stored by column", bold=True)
for i, r in enumerate(T):
    d.text(40, Y + H * i + H / 2, i + 1, size=13, color=GREY)
    d.cells(60, Y + H * i, r, w=62, h=H, fills={j: PALE["grey"] for j in range(3)})
    d.text(362, Y + H * i + H / 2, i + 1, size=13, color=GREY)
    d.box(660, Y + H * i, 70, H, r[2], fill=PALE["green"] if i in hit else "#ffffff", bold=i in hit)
for c, x, want in ((0, 385, "IT"), (1, 520, "desk")):
    i = 0
    for v, g in groupby(r[c] for r in T):
        n = len(list(g))
        d.box(x, Y + H * i, 100, H * n, f"{v} × {n}", fill=PALE["blue"] if v == want else "#ffffff", bold=v == want)
        i += n
for x, t in ((91, "country"), (153, "product"), (215, "amount"), (435, "country"), (570, "product"), (695, "amount")):
    d.text(x, 50, t, size=13)
d.text(153, 362, "a scan reads all 24 values", size=13)
d.text(560, 362, f"rows {hit[0] + 1} to {hit[-1] + 1}: {' + '.join(str(T[i][2]) for i in hit)} = {sum(T[i][2] for i in hit)}", bold=True)
d.save(__file__)
