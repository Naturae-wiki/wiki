"""Every configuration of the matching machine on input 0011, computed by running it,
beside its state diagram. Used by theory-of-computation/computability/turing-machines."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

delta = {("a", "0"): ("b", "_", 1), ("a", "_"): ("accept", "_", 1),
         ("b", "0"): ("b", "0", 1), ("b", "1"): ("b", "1", 1), ("b", "_"): ("c", "_", -1),
         ("c", "1"): ("d", "_", -1),
         ("d", "0"): ("d", "0", -1), ("d", "1"): ("d", "1", -1), ("d", "_"): ("a", "_", 1)}
word = "0011"
tape, pos, state = dict(enumerate(word)), 0, "a"
rows = [(state, pos, dict(tape))]
while state != "accept":
    state, tape[pos], move = *(t := delta[state, tape.get(pos, "_")])[:2], t[2]
    pos += move
    rows.append((state, pos, dict(tape)))
FILL = {"a": PALE["ochre"], "b": PALE["blue"], "c": PALE["red"], "d": PALE["green"], "accept": PALE["grey"]}
d = Diagram(760, 520)
d.text(30, 20, "step", size=13, color=GREY)
d.text(85, 20, "state", size=13, color=GREY)
d.text(210, 20, "tape", size=13, color=GREY)
for i, (q, p, t) in enumerate(rows):
    y = 34 + i * 29
    d.text(30, y + 12, i)
    d.text(85, y + 12, q, bold=True)
    d.cells(120, y, [t.get(k, "_").replace("_", "") for k in range(-1, 5)], w=30, h=24, fills={p + 1: FILL[q]})
    d.box(120 + (p + 1) * 30, y, 30, 24, stroke=INK, lw=3)
A, B, C, D, Z = (430, 170), (620, 170), (620, 350), (430, 350), (430, 460)
for (x, y), s in zip((A, B, C, D), "abcd"):
    d.node(x, y, s, r=22, fill=FILL[s], bold=True)
d.text(430, 104, "start", size=13)
d.box(385, 442, 90, 36, "accept", fill=FILL["accept"], r=8, bold=True)
d.line([(430, 116), (430, 147)], arrow=True)
d.edge(A, B, "0 → blank, R", r=22, arrow=True)
d.edge(B, C, "", r=22, arrow=True)
d.text(632, 260, "blank → blank, L", size=13, anchor="start")
d.edge(C, D, "", r=22, arrow=True)
d.text(525, 334, "1 → blank, L", size=13)
d.edge(D, A, "", r=22, arrow=True)
d.text(440, 260, "blank → blank, R", size=13, anchor="start")
d.line([(408, 170), (350, 200), (350, 460), (384, 460)], arrow=True)
d.text(360, 428, "blank → blank, R", size=13, anchor="start")
d.loop(*B, "keep 0 or 1, R", r=22)
d.line([(421, 370), (421, 396), (439, 396), (439, 371)], arrow=True)
d.text(450, 396, "keep 0 or 1, L", size=13, anchor="start")
d.save(__file__)
