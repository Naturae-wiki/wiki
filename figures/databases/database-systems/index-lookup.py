"""A two-level B+-tree index on customer above a table of twelve orders in four pages, with the
search for customer 3 traced. Used by databases/database-systems/database-indexes."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

CUSTOMER = [7, 3, 9, 3, 5, 1, 9, 7, 3, 8, 2, 5]
WANT = 3
entries = sorted((c, i + 1) for i, c in enumerate(CUSTOMER))
leaves = [entries[i:i + 4] for i in range(0, 12, 4)]

d = Diagram(800, 420)
W, H = 46, 40
LX, LY = [40, 306, 572], 130
d.text(8, 30, "root", bold=True, anchor="start")
d.text(8, 105, "leaves", bold=True, anchor="start")
d.text(664, 190, "customer above, order below", size=13)
d.text(8, 290, "table", bold=True, anchor="start")
d.text(688, 294, "order above, customer below", size=13)

seps = [leaf[0][0] for leaf in leaves[1:]]
d.cells(LX[1] + 2 * W - 60, 20, seps, w=60, h=32, fills={0: PALE["ochre"], 1: PALE["ochre"]}, bold=True)
used = [any(c == WANT for c, _ in leaf) for leaf in leaves]
first = used.index(True)
for j, x in enumerate(LX):
    hit = j == first
    d.line([(LX[1] + 2 * W - 60 + 60 * j, 52), (x + 2 * W, LY - 2)], color=RED if hit else GREY,
           lw=2.5 if hit else 1.2, arrow=True)

pos = {}
for j, leaf in enumerate(leaves):
    for i, (c, o) in enumerate(leaf):
        on = c == WANT
        d.box(LX[j] + i * W, LY, W, H, f"{c}\n#{o}", fill=PALE["red"] if on else "#ffffff", size=13, bold=on)
        pos[o] = LX[j] + (i + .5) * W
    if j < 2:
        both = used[j] and used[j + 1]
        d.line([(LX[j] + 4 * W, LY + H / 2), (LX[j + 1] - 2, LY + H / 2)], color=RED if both else GREY,
               lw=2.5 if both else 1.2, arrow=True)

TX, TY, TW = [40, 232, 424, 616], 310, 48
for p in range(4):
    rows = range(p * 3 + 1, p * 3 + 4)
    hit = any(CUSTOMER[o - 1] == WANT for o in rows)
    for i, o in enumerate(rows):
        on = CUSTOMER[o - 1] == WANT
        x = TX[p] + i * TW
        d.box(x, TY, TW, H, f"#{o}\n{CUSTOMER[o - 1]}", fill=PALE["red"] if on else "#ffffff", size=13, bold=on)
        if on:
            d.line([(pos[o], LY + H), (x + TW / 2, TY - 2)], color=RED, lw=2, arrow=True)
    d.text(TX[p] + 1.5 * TW, TY + H + 16, f"page {p + 1}" + (", read" if hit else ""), bold=hit)
n = len({(o - 1) // 3 for c, o in entries if c == WANT})
d.text(400, 400, f"Search for customer {WANT}: 1 root + {sum(used)} leaves + {n} table pages = {1 + sum(used) + n} reads; "
       "a full scan needs 4.", size=14)
d.save(__file__)
