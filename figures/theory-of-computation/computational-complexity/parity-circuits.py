"""An XOR block of four gates and two arrangements of three blocks for the parity of four bits;
depths are computed from the wiring. Used by theory-of-computation/computational-complexity/boolean-circuit-complexity."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, PALE

d = Diagram(820, 340)
d.text(150, 20, "One XOR block", bold=True)
gate = {"OR": ("x", "y"), "AND1": ("x", "y"), "NOT": ("AND1",), "AND2": ("OR", "NOT")}
dep = {"x": 0, "y": 0}
for g, ins in gate.items():
    dep[g] = 1 + max(dep[i] for i in ins)
for name, y in (("x", 100), ("y", 200)):
    d.text(18, y, name, italic=True, size=16)
    d.line([(28, y), (75, 100)], arrow=True)
    d.line([(28, y), (75, 200)], arrow=True)
d.line([(123, 200), (145, 200)], arrow=True)
d.line([(123, 100), (225, 143)], arrow=True)
d.line([(193, 200), (225, 157)], arrow=True)
d.line([(273, 150), (300, 150)], arrow=True)
for g, (x, y) in {"OR": (75, 100), "AND1": (75, 200), "NOT": (145, 200), "AND2": (225, 150)}.items():
    d.box(x, y - 17, 48, 34, g.rstrip("12"), fill=PALE["blue"], r=5)
    d.text(x + 24, y + 30, f"depth {dep[g]}", size=12)


def block(x, y, a, b):
    d.box(x, y - 17, 48, 34, "XOR", fill=PALE["green"], r=5)
    v = max(a, b) + dep["AND2"]
    d.text(x + 24, y - 28, f"depth {v}", size=12)
    return v


d.text(590, 20, "Chain", bold=True)
v = 0
for k in range(3):
    x = 420 + k * 120
    d.line([(x - 40 if k == 0 else x - 72, 72), (x, 72)], arrow=True)
    d.line([(x - 40, 120), (x, 82)], arrow=True)
    d.text(x - 48, 126, f"x{'₂₃₄'[k]}", size=14)
    v = block(x, 72, v, 0)
d.text(368, 72, "x₁", size=14)
d.line([(708, 72), (745, 72)], arrow=True)
d.text(590, 175, "Tree", bold=True)
a = block(470, 230, 0, 0)
b = block(470, 300, 0, 0)
for i, y in enumerate((222, 238, 292, 308)):
    d.line([(420, y), (470, y)], arrow=True)
    d.text(406, y, f"x{'₁₂₃₄'[i]}", size=14)
d.line([(518, 230), (610, 258)], arrow=True)
d.line([(518, 300), (610, 272)], arrow=True)
block(610, 265, a, b)
d.line([(658, 265), (695, 265)], arrow=True)
d.save(__file__)
