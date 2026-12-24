"""Objects, method tables and method bodies of the C example of dynamic dispatch.
Used by the page Polymorphism."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, BLUE, GREY, PALE

areas = {"square": lambda a, b: a * a, "rectangle": lambda a, b: a * b}
objects = [("square", 3, 0), ("rectangle", 2, 5), ("square", 4, 0)]
colour = {"square": PALE["blue"], "rectangle": PALE["ochre"]}
line = {"square": BLUE, "rectangle": RED}

d = Diagram(780, 345)
for x, t in ((20, "Objects"), (290, "One table per class"), (560, "Method bodies")):
    d.text(x, 18, t, size=15, bold=True, anchor="start")
ty = {"square": 60, "rectangle": 210}
for n, y in ty.items():
    d.text(290, y - 10, f"table {n}", size=13, anchor="start", italic=True)
    d.box(290, y + 4, 180, 30, "area", fill=colour[n])
    d.box(290, y + 34, 180, 30, f'name: "{n}"', fill=colour[n])
    d.box(560, y - 2, 200, 42, f"{n}_area\nreturn " + ("a * a" if n == "square" else "a * b"), size=13, mono=True)
    d.line([(420, y + 19), (558, y + 19)], arrow=True, color=line[n], lw=2, dash="6 4" if n == "rectangle" else None)
total = 0
for i, (n, a, b) in enumerate(objects):
    y = 34 + i * 98
    area = areas[n](a, b)
    total += area
    d.text(20, y + 14, f"shapes[{i}]", size=13, italic=True, anchor="start")
    d.text(20, y + 40, f"area {area}", size=13, anchor="start")
    d.box(95, y, 100, 26, "table", fill=colour[n], size=13)
    d.box(95, y + 26, 100, 26, f"a = {a}", size=13)
    d.box(95, y + 52, 100, 26, f"b = {b}", size=13)
    d.line([(195, y + 13), (286, ty[n] + 19 + (8 if i == 2 else 0))], arrow=True, color=line[n], lw=2,
           dash="6 4" if n == "rectangle" else None)
d.text(20, 328, f"Sum of the areas: {total}. Solid arrows: square; dashed arrows: rectangle.", size=13, anchor="start")
d.save(__file__)
