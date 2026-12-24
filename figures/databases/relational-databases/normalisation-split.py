"""Decomposition of the exam table into BCNF: projections computed from the rows.
Used by the page Database normalisation."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

cols = ["student", "course", "teacher", "office", "grade"]
rows = [("Ada", "Algebra", "Neri", "B12", 28), ("Bruno", "Algebra", "Neri", "B12", 24),
        ("Ada", "Logic", "Neri", "B12", 30), ("Carla", "Physics", "Galli", "C03", 27)]


def project(names):
    seen = []
    for r in rows:
        t = tuple(r[cols.index(n)] for n in names)
        if t not in seen:
            seen.append(t)
    return seen


# the join of the three projections gives the original rows back
E, C, T = project(["student", "course", "grade"]), project(["course", "teacher"]), project(["teacher", "office"])
join = {(s, c, t, o, g) for s, c, g in E for c2, t in C if c == c2 for t2, o in T if t == t2}
assert join == set(rows)

d = Diagram(720, 400)
W, H = 78, 28


def table(x, y, name, head, data, key, shade=lambda i, j: False):
    d.text(x, y, name, size=15, bold=True, anchor="start")
    for j, h in enumerate(head):
        d.box(x + j * W, y + 14, W, H, h, fill=PALE["grey"], size=13, bold=h in key)
        for i, r in enumerate(data):
            d.box(x + j * W, y + 14 + (i + 1) * H, W, H, r[j], size=13,
                  fill=PALE["ochre"] if shade(i, j) else "#ffffff")


seen = set()
rep = set()
for i, r in enumerate(rows):
    for j, fact in ((2, r[1:3]), (3, r[2:4])):
        if fact in seen:
            rep.add((i, j))
        seen.add(fact)
table(165, 18, "One table: repeated facts shaded", cols, rows, ["student", "course"], lambda i, j: (i, j) in rep)
table(20, 218, "Exam", ["student", "course", "grade"], E, ["student", "course"])
table(300, 218, "Course", ["course", "teacher"], C, ["course"])
table(500, 218, "Teacher", ["teacher", "office"], T, ["teacher"])
for x0, x1 in ((280, 140), (360, 378), (440, 578)):
    d.line([(x0, 178), (x1, 206)], arrow=True)
d.text(20, 388, "Bold column names form the key.", size=13, anchor="start")
d.save(__file__)
