"""Eight heap objects after two roots are cleared, with reference counts and the result of marking,
both computed. Used by programming-languages/language-concepts/garbage-collection."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, GREY, PALE

HEAP = {"A": "BC", "B": "D", "C": "D", "D": "", "E": "F", "F": "EG", "G": "", "H": "G"}
ROOTS = {"p": "A", "q": "E", "s": "H"}
AT = {"A": (170, 150), "B": (280, 80), "C": (280, 220), "D": (390, 150),
      "E": (500, 80), "F": (610, 80), "G": (720, 150), "H": (610, 220)}
RAT = {"p": (60, 150), "q": (500, 335), "s": (610, 335)}

count = {x: 0 for x in HEAP}
for y in "".join(HEAP.values()) + "".join(ROOTS.values()):
    count[y] += 1
freed = set()


def drop(x):
    count[x] -= 1
    if count[x] == 0:
        freed.add(x)
        for y in HEAP[x]:
            drop(y)


drop("E"); drop("H")
marked, stack = set(), ["A"]
while stack:
    x = stack.pop()
    if x not in marked:
        marked.add(x)
        stack.extend(HEAP[x])

d = Diagram(800, 390)
R = 24
d.box(110, 25, 670, 250, stroke=GREY, dash="4 4", r=10, lw=1)
d.text(122, 42, "heap", anchor="start", size=13, color=GREY)
for x, ys in HEAP.items():
    for y in ys:
        d.edge(AT[x], AT[y], r=R, arrow=True, bend=12 if {x, y} == {"E", "F"} else 0, lw=2 if x in marked else 1.5,
               dash="3 4" if x in freed else None, color=INK if x in marked else GREY)
for x, (cx, cy) in AT.items():
    fill = PALE["green"] if x in marked else ("#ffffff" if x in freed else PALE["red"])
    d.node(cx, cy, f"{x}", r=R, fill=fill, lw=2.5 if x in marked else 1.2, bold=True, size=16)
    d.text(cx, cy + 37, f"count {count[x]}", size=13)
for v, (cx, cy) in RAT.items():
    d.box(cx - 18, cy - 16, 36, 32, v, fill=PALE["blue"], bold=True)
d.line([(78, 150), (170 - R, 150)], lw=2, arrow=True)
d.text(60, 186, "root", size=13)
d.text(555, 368, "q and s have been cleared", size=13)
for x, y, fill, lw, s in [(130, 310, PALE["green"], 2.5, "marked from p: live"),
                          (130, 338, PALE["red"], 1.2, "not marked, count above 0"),
                          (130, 366, "#ffffff", 1.2, "count 0: freed by both methods")]:
    d.node(x, y, r=9, fill=fill, lw=lw)
    d.text(x + 18, y, s, anchor="start", size=13)
d.save(__file__)
