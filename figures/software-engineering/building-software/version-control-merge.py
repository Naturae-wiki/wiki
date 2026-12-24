"""Commit graph with a merge, and the three-way merge of a four-line file, computed.
Used by software-engineering/building-software/version-control."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

B = ["port 80", "log off", "size 10", "lang en"]
C = ["port 80", "log on", "size 20", "lang en"]
E = ["port 8080", "log off", "size 30", "lang en"]


def merge(o, a, b):
    if a == b or b == o:
        return a
    return b if a == o else "CONFLICT"


d = Diagram(720, 390)
pos = {"A": (100, 60), "B": (220, 60), "C": (400, 60), "D": (310, 135), "E": (430, 135), "M": (550, 60)}
for child, parent in [("B", "A"), ("C", "B"), ("D", "B"), ("E", "D"), ("M", "C"), ("M", "E")]:
    d.edge(pos[child], pos[parent], arrow=True)
fill = {"B": PALE["ochre"], "C": PALE["blue"], "E": PALE["green"]}
for c, (x, y) in pos.items():
    d.node(x, y, c, fill=fill.get(c, "#ffffff"), lw=3 if c == "B" else 1.5, bold=True)
d.text(220, 26, "merge base", size=13)
d.box(600, 46, 70, 28, "main", r=8, fill=PALE["grey"], size=13)
d.line([(600, 60), (568, 60)], arrow=True)
d.box(490, 122, 80, 28, "feature", r=8, fill=PALE["grey"], size=13)
d.line([(490, 136), (448, 135)], arrow=True)
d.text(110, 135, "arrows point to parents", size=12)

ws = [150, 150, 150, 170]
rows = [["base B", "main, C", "feature, E", "result, M"]] + [[o, a, b, merge(o, a, b)] for o, a, b in zip(B, C, E)]
for r, vals in enumerate(rows):
    x = 50
    for i, (v, w) in enumerate(zip(vals, ws)):
        changed = r and i in (1, 2) and v != vals[0]
        f = PALE["red"] if v == "CONFLICT" else (PALE["ochre"] if changed else "#ffffff")
        d.box(x, 180 + 34 * r, w, 34, v, fill=PALE["grey"] if r == 0 else f, bold=r == 0 or bool(changed) or v == "CONFLICT")
        x += w
d.text(360, 370, "bold, shaded cells differ from the base", size=12)
d.save(__file__)
