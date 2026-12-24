"""State diagram of the Moore detector of 101 and the structure of its circuit.
Used by computer-architecture/digital-logic/finite-state-machines."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

d = Diagram(780, 330)
P = {0: (70, 110), 1: (300, 110), 2: (300, 260), 3: (70, 260)}
R = 28


def step(s, x):
    q1, q0 = s >> 1, s & 1
    return ((1 - x) & q0 | x & q1 & (1 - q0)) << 1 | x


edges = {}
for s in P:
    for x in (0, 1):
        edges[s, step(s, x)] = f"x = {x}"
for (a, b), lab in edges.items():
    if a == b:
        d.loop(*P[a], lab, r=R)
    elif (a, b) in ((2, 3), (3, 2)):
        d.edge(P[a], P[b], lab, r=R, arrow=True, bend=16)
    elif (a, b) == (3, 1):
        d.edge(P[a], P[b], "", r=R, arrow=True)
        d.text(118, 198, lab, size=13)
    elif (a, b) == (2, 0):
        d.edge(P[a], P[b], "", r=R, arrow=True)
        d.text(252, 198, lab, size=13)
    elif (a, b) == (1, 2):
        d.edge(P[a], P[b], "", r=R, arrow=True)
        d.text(309, 180, lab, size=13, anchor="start")
    else:
        d.edge(P[a], P[b], lab, r=R, arrow=True)
for s, (x, y) in P.items():
    d.node(x, y, r=R, fill=PALE["green"] if s == 3 else "#ffffff")
    d.text(x, y - 7, f"S{s} = {s:02b}", size=12, bold=True)
    d.text(x, y + 10, f"z = {int(s == 3)}", size=12)
d.line([(12, 110), (42, 110)], arrow=True)
d.text(22, 94, "reset", size=12)

# circuit
d.box(470, 90, 100, 90, "next-state\nlogic", fill=PALE["blue"])
d.box(630, 90, 44, 90, "", fill=PALE["ochre"])
d.text(652, 118, "q1"); d.text(652, 152, "q0")
d.text(652, 76, "register", size=13)
d.line([(420, 112), (470, 112)], arrow=True); d.text(408, 112, "x")
d.line([(570, 118), (630, 118)], arrow=True, color=BLUE); d.text(600, 105, "D1", size=13)
d.line([(570, 152), (630, 152)], arrow=True, color=BLUE); d.text(600, 139, "D0", size=13)
d.line([(674, 135), (705, 135), (705, 230), (440, 230), (440, 158), (470, 158)], arrow=True, color=RED)
d.text(560, 246, "present state fed back", size=13)
d.line([(705, 135), (705, 60)], color=RED)
d.box(665, 20, 80, 40, "AND", fill=PALE["green"])
d.line([(745, 40), (765, 40)], arrow=True); d.text(768, 58, "z")
d.line([(652, 205), (652, 180)], arrow=True); d.text(635, 214, "clock", size=12)
d.save(__file__)
