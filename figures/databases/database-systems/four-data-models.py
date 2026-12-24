"""One order (Ada buys a lamp and a desk) as key-value pair, document, wide-column row and graph.
Used by databases/database-systems/non-relational-databases."""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

ORDER = {"customer": "ada", "lines": [{"product": "p1", "name": "Lamp", "qty": 1},
                                      {"product": "p2", "name": "Desk", "qty": 1}]}
d = Diagram(800, 470)
for x, y, t in ((0, 0, "key-value"), (400, 0, "document"), (0, 235, "wide-column"), (400, 235, "graph")):
    d.box(x + 6, y + 6, 388, 223, stroke=GREY, lw=1, r=6)
    d.text(x + 22, y + 26, t, size=15, bold=True, anchor="start")

# key-value: the value is opaque bytes
raw = json.dumps(ORDER).encode().hex(" ").split()
d.box(24, 86, 96, 60, "order:1", fill=PALE["blue"], mono=True)
d.line([(120, 116), (164, 116)], arrow=True)
d.box(166, 66, 214, 100)
for i in range(4):
    d.text(273, 82 + i * 22, " ".join(raw[8 * i:8 * i + (7 if i == 3 else 8)]) + (" …" if i == 3 else ""), size=13, mono=True, color=GREY)
d.text(200, 200, f"{len(raw)} bytes, not interpreted", size=13)

# document: nested fields visible to the store
d.text(422, 54, "order:1", size=13, mono=True, anchor="start", color=BLUE, bold=True)
text = ["{ customer: " + ORDER["customer"] + ",", "  lines: ["]
text += ["    { " + ", ".join(f"{k}: {v}" for k, v in l.items()) + " }" + ("," if i == 0 else "")
         for i, l in enumerate(ORDER["lines"])] + ["  ]", "}"]
for i, row in enumerate(text):
    d.text(422, 78 + i * 20, row, size=13, mono=True, anchor="start")
d.text(600, 212, "every field can be searched", size=13)

# wide-column: cells sorted by column key
cells = [("customer", ORDER["customer"])] + [(f"line:{l['product']}", f"{l['name']} ×{l['qty']}") for l in ORDER["lines"]]
d.text(62, 296, "row key", size=12, color=GREY)
d.box(20, 312, 84, 62, "order:1", fill=PALE["blue"], mono=True, size=13)
for i, (c, v) in enumerate(sorted(cells)):
    x = 112 + i * 90
    d.box(x, 312, 90, 31, c, fill=PALE["ochre"], size=13)
    d.box(x, 343, 90, 31, v, size=13)
d.text(247, 296, "column keys, in sorted order", size=12, color=GREY)
d.text(200, 430, "neighbouring cells are read together", size=13)

# graph
A, O, P = (450, 345), (575, 345), [(720, 290), (720, 400)]
d.edge(A, O, "placed", r=28, arrow=True)
for l, p, g in zip(ORDER["lines"], P, (16, -16)):
    d.edge(O, p, r=28, arrow=True)
    d.text(645, p[1] + (4 if g > 0 else -4), f"contains {l['qty']}", size=12)
    d.node(*p, l["name"], r=28, fill=PALE["green"], size=13)
d.node(*A, "Ada", r=28, fill=PALE["blue"], size=13)
d.node(*O, "order 1", r=28, fill=PALE["ochre"], size=12)
d.text(520, 445, "edges are followed directly", size=13)
d.save(__file__)
