"""The automaton fragments that join smaller fragments for R and S into concatenation, union and star.
Used by theory-of-computation/automata-and-languages/regular-expressions."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(740, 290)
def frag(x, y, name, w=110):
    d.box(x - 16, y - 22, w + 32, 44, "", fill=PALE["blue"], stroke=BLUE, r=20, dash="5 4")
    d.lines.insert(0, d.shapes.pop())  # behind the arrows
    d.node(x, y, "", r=9)
    d.node(x + w, y, "", r=9)
    d.text(x + w / 2, y, name)
    return (x, y), (x + w, y)
def e(a, b, label="ε", **k):
    d.edge(a, b, label, r=9, arrow=True, **k)
def end(p, last):
    d.node(*p, "", r=9, double=False)
    if last:
        d.node(*p, "", r=5)
d.text(16, 20, "a single symbol a", anchor="start", bold=True)
d.line([(20, 70), (41, 70)], arrow=True)
e((50, 70), (150, 70), "a"); end((50, 70), 0); end((150, 70), 1)
d.text(270, 20, "concatenation RS", anchor="start", bold=True)
a = frag(310, 70, "R"); b = frag(520, 70, "S")
d.line([(276, 70), (301, 70)], arrow=True); e(a[1], b[0]); end(b[1], 1)
d.text(16, 140, "union R|S", anchor="start", bold=True)
s, t = (50, 220), (320, 220)
d.line([(20, 220), (41, 220)], arrow=True)
for y, n in ((185, "R"), (255, "S")):
    f = frag(130, y, n)
    e(s, f[0], gap=14 if n == "R" else -14); e(f[1], t, gap=14 if n == "R" else -14)
end(s, 0); end(t, 1)
d.text(400, 140, "star R*", anchor="start", bold=True)
s, t = (430, 220), (690, 220)
d.line([(400, 220), (421, 220)], arrow=True)
f = frag(505, 220, "R")
e(s, f[0]); e(f[1], t)
e(f[1], f[0], bend=-36)
e(s, t, bend=-44)
end(s, 0); end(t, 1)
d.save(__file__)
