"""Rows present after each clause of the example query of the page SQL, computed with SQLite."""
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, GREY, PALE

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE student (id INTEGER, name TEXT)")
db.execute("CREATE TABLE exam (student INTEGER, course TEXT, grade INTEGER)")
db.executemany("INSERT INTO student VALUES (?,?)", [(1, "Ada"), (2, "Bruno"), (3, "Carla"), (4, "Dario")])
db.executemany("INSERT INTO exam VALUES (?,?,?)", [(1, "Algebra", 28), (1, "Logic", 30), (2, "Algebra", 24),
                                                   (2, "Logic", 17), (3, "Algebra", 27), (3, "Logic", 21)])
joined = db.execute("SELECT name, course, grade FROM student JOIN exam ON student = id ORDER BY id, course").fetchall()
kept = [r for r in joined if r[2] >= 18]
groups = {}
for r in kept:
    groups.setdefault(r[0], []).append(r[2])

H, TOP = 30, 74
d = Diagram(800, 340)


def table(x, title, sub, head, widths, rows, struck=(), fills=None, y0=TOP):
    d.text(x, 20, title, size=15, bold=True, anchor="start")
    d.text(x, 40, sub, size=12, color=GREY, anchor="start")
    cx = x
    for h, w in zip(head, widths):
        d.text(cx + w / 2, y0 - 14, h, size=12, italic=True)
        cx += w
    for i, r in enumerate(rows):
        cx = x
        for v, w in zip(r, widths):
            d.box(cx, y0 + i * H, w, H, v, fill=(fills or {}).get(i, "#ffffff"), size=13,
                  color=RED if i in struck else INK)
            cx += w
        if i in struck:
            d.shapes.append(f'<path d="M{x + 4} {y0 + i * H + H / 2} H{cx - 4}" stroke="{RED}" stroke-width="1.5"/>')


shade = {"Ada": PALE["blue"], "Bruno": PALE["ochre"], "Carla": PALE["green"]}
drop = [i for i, r in enumerate(joined) if r[2] < 18]
table(16, "FROM, JOIN", f"{len(joined)} rows", ["name", "course", "grade"], [56, 68, 46], joined)
table(222, "WHERE", f"grade ≥ 18: {len(kept)} rows left", ["name", "course", "grade"], [56, 68, 46], joined, drop)
g = [(n, ", ".join(map(str, v)), len(v)) for n, v in groups.items()]
table(428, "GROUP BY, HAVING", "keep groups with ≥ 2 rows", ["name", "grades", "count"], [56, 68, 46], g,
      [i for i, r in enumerate(g) if r[2] < 2], {i: shade[r[0]] for i, r in enumerate(g)})
out = sorted(((n, len(v), sum(v) / len(v)) for n, v in groups.items() if len(v) >= 2), key=lambda r: -r[2])
table(634, "SELECT, ORDER BY", "one row per group", ["name", "passed", "mean"], [50, 50, 50], out, (),
      {i: shade[r[0]] for i, r in enumerate(out)})
for x in (190, 396, 602):
    d.line([(x, TOP + 45), (x + 26, TOP + 45)], arrow=True, lw=2)
d.text(16, 300, "A line through a row or group means that this clause removes it. Dario has no exam and", size=13, anchor="start")
d.text(16, 320, "drops out in the inner join.", size=13, anchor="start")
d.save(__file__)
