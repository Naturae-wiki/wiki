"""The automaton of a small scanner and its run on "if8<=12.max": one row per token, with the state
after each character and the last accepting state marked. The run is computed from the table.
Used by programming-languages/compilers/lexical-analysis."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, RED, GREY

STEP = {("S", "letter"): "ID", ("ID", "letter"): "ID", ("ID", "digit"): "ID",
        ("S", "digit"): "INT", ("INT", "digit"): "INT", ("INT", "."): "P", ("P", "digit"): "DEC",
        ("DEC", "digit"): "DEC", ("S", "."): "DOT", ("S", "<"): "LT", ("LT", "="): "LE"}
ACCEPT = {"ID", "INT", "DEC", "DOT", "LT", "LE"}
TEXT = "if8<=12.max"


def kind(c):
    return "letter" if c.isalpha() else "digit" if c.isdigit() else c


d = Diagram(760, 610)
d.text(16, 18, "(a) The automaton", anchor="start", bold=True)
R = 23
pos = {"S": (90, 180), "ID": (300, 75), "INT": (300, 165), "P": (450, 165), "DEC": (600, 165),
       "DOT": (300, 235), "LT": (300, 300), "LE": (450, 300)}
d.line([(30, 180), (90 - R, 180)], arrow=True)
for (p, k), q in STEP.items():
    if p == q:
        continue
    d.edge(pos[p], pos[q], k if p != "S" else "", r=R, arrow=True)
d.text(185, 104, "letter", size=13)
d.text(215, 158, "digit", size=13)
d.text(215, 200, ".", size=16)
d.text(215, 273, "<", size=14)
d.loop(*pos["ID"], "", r=R)
d.text(330, 38, "letter or digit", size=13, anchor="start")
for s in ("INT", "DEC"):
    d.loop(*pos[s], "", r=R)
    d.text(pos[s][0] + 30, 128, "digit", size=13, anchor="start")
for s, (x, y) in pos.items():
    d.node(x, y, s, r=R, double=s in ACCEPT, size=13)

d.text(16, 355, "(b) The run on " + TEXT, anchor="start", bold=True)
W, X0, Y0 = 46, 110, 375
d.cells(X0, Y0, list(TEXT) + ["end"], w=W, h=30, fills={i: PALE["grey"] for i in range(12)})
i, row = 0, 0
while i < len(TEXT):
    y = Y0 + 40 + row * 36
    s, j, states, last = "S", i, [], None
    while j < len(TEXT) and (s, kind(TEXT[j])) in STEP:
        s = STEP[s, kind(TEXT[j])]
        states.append(s)
        j += 1
        if s in ACCEPT:
            last = (s, j)
    for k, s in enumerate(states):
        on = i + k == last[1] - 1
        d.box(X0 + (i + k) * W, y, W, 28, s, fill=PALE["green"] if on else "#ffffff",
              lw=2.5 if on else 1, size=13, bold=on)
    d.text(X0 + j * W + W / 2, y + 14, "stop", size=13, color=RED, italic=True)
    d.text(16, y + 14, f"token {row + 1}", anchor="start", size=13)
    d.text(752, y + 14, f"{last[0]}  {TEXT[i:last[1]]}", anchor="end", size=13, bold=True)
    i, row = last[1], row + 1
d.save(__file__)
