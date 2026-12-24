"""Entity-relationship diagram of the library example (crow's foot notation) and the tables derived from it.
Used by the page Entity-relationship model."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, BLUE, GREY, PALE

d = Diagram(820, 420)
W, Y, HB = 116, 50, 78
X = {"Author": 14, "Book": 238, "Copy": 462, "Member": 690}
attrs = {"Author": ["id", "name"], "Book": ["isbn", "title"], "Copy": ["number"], "Member": ["id", "name"]}


def underline(x, y, s, size):
    w = len(s) * size * 0.54
    d.shapes.append(f'<path d="M{x - w / 2:.1f} {y + size * .62:.1f} h{w:.1f}" stroke="{INK}" stroke-width="1.2" fill="none"/>')


for n, x in X.items():
    d.box(x, Y, W, HB, fill=PALE["blue"])
    if n == "Copy":
        d.box(x + 4, Y + 4, W - 8, HB - 8)
    d.text(x + W / 2, Y + 18, n, size=15, bold=True)
    for i, a in enumerate(attrs[n]):
        d.text(x + W / 2, Y + 41 + i * 20, a, size=13)
        if i == 0:
            underline(x + W / 2, Y + 41, a, 13)

yl = Y + HB / 2


def end(x, s, lo, hi):
    """Symbols at an end of a line that touches a box at x; s = +1 if the line leaves to the right."""
    if hi == "many":
        for dy in (-9, 9):
            d.line([(x, yl + dy), (x + s * 14, yl)])
    else:
        d.line([(x + s * 9, yl - 8), (x + s * 9, yl + 8)])
    if lo == 0:
        d.shapes.append(f'<circle cx="{x + s * 21}" cy="{yl}" r="5" fill="#ffffff" stroke="{INK}" stroke-width="1.5"/>')
    else:
        d.line([(x + s * 19, yl - 8), (x + s * 19, yl + 8)])


def rel(a, b, name, attr, ea, eb):
    x0, x1 = X[a] + W, X[b]
    d.line([(x0, yl), (x1, yl)])
    end(x0, 1, *ea)
    end(x1, -1, *eb)
    d.text((x0 + x1) / 2, yl - 24, name, size=14, italic=True)
    if attr:
        d.text((x0 + x1) / 2, yl + 24, attr, size=13, color=GREY)


rel("Author", "Book", "wrote", "position", (1, "many"), (1, "many"))
rel("Book", "Copy", "has", "", (1, "one"), (0, "many"))
rel("Copy", "Member", "borrows", "due", (0, "many"), (0, "one"))
d.text(14, 20, "Diagram (the double box marks a weak entity)", size=14, bold=True, anchor="start")
d.text(14, 186, "Tables", size=14, bold=True, anchor="start")

tables = [("author", 14, 212, [("id", 1, 0), ("name", 0, 0)]),
          ("wrote", 214, 212, [("author", 1, 1), ("isbn", 1, 1), ("position", 0, 0)]),
          ("book", 540, 212, [("isbn", 1, 0), ("title", 0, 0)]),
          ("copy", 14, 318, [("isbn", 1, 1), ("number", 1, 0), ("member", 0, 1), ("due", 0, 0)]),
          ("member", 540, 318, [("id", 1, 0), ("name", 0, 0)])]
for n, x, y, cols in tables:
    d.text(x, y, n, size=14, color=BLUE, anchor="start", bold=True)
    for i, (c, key, fk) in enumerate(cols):
        d.box(x + i * 88, y + 14, 88, 32, fill=PALE["ochre"] if fk else "#ffffff")
        d.text(x + i * 88 + 44, y + 30, c + (" FK" if fk else ""), size=13)
        if key:
            underline(x + i * 88 + (32 if fk else 44), y + 30, c, 13)
d.text(14, 396, "Underlined: primary key.  FK (shaded): foreign key.", size=13, anchor="start")
d.save(__file__)
