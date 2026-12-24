"""The three relations of the lending library with their keys and the foreign keys between them.
Used by databases/relational-databases/relational-model; the algebra page uses the same data."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

MEMBER = (["member", "name", "city"], [(1, "Ada", "Turin"), (2, "Bruno", "Pisa"), (3, "Carla", "Turin")])
BOOK = (["book", "title", "shelf"], [("B1", "Emma", "N2"), ("B2", "Dracula", "N1"), ("B3", "Ulysses", "N2")])
LOAN = (["member", "book", "day"], [(1, "B1", 3), (1, "B2", 3), (2, "B1", 9), (3, "B2", 9)])


def table(d, x, y, name, rel, key, w=72, h=28):
    head, rows = rel
    d.text(x, y - 16, name, size=15, bold=True, anchor="start")
    for i, a in enumerate(head):
        d.box(x + i * w, y, w, h, a, fill=PALE["ochre"] if a in key else PALE["grey"], bold=a in key, size=13)
        for j, r in enumerate(rows):
            d.box(x + i * w, y + (j + 1) * h, w, h, r[i], size=13, fill="#ffffff", lw=1)


if __name__ == "__main__":
    d = Diagram(760, 330)
    table(d, 20, 40, "Member", MEMBER, {"member"})
    table(d, 524, 40, "Book", BOOK, {"book"})
    table(d, 272, 150, "Loan", LOAN, {"book", "day"})
    # foreign keys: Loan.member -> Member.member, Loan.book -> Book.book
    d.line([(272, 164), (252, 164), (252, 206), (56, 206), (56, 156)], color=BLUE, arrow=True, lw=2)
    d.line([(380, 150), (380, 54), (522, 54)], color=BLUE, arrow=True, lw=2)
    d.text(150, 222, "foreign key", size=13, color=BLUE); d.text(446, 40, "foreign key", size=13, color=BLUE)
    d.box(20, 262, 22, 18, "", fill=PALE["ochre"])
    d.text(50, 271, "primary key", size=13, anchor="start")
    d.save(__file__)
