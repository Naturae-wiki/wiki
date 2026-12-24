"""Two object files and the executable made from them, with the patched distances computed.
Used by content/programming-languages/compilers/linking-and-loading.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, BLUE, PALE

MAIN, ADD, COUNTER = 0x401000, 0x401000 + 29, 0x404000
val = lambda S, A, P: hex(S + A - P)
d = Diagram(760, 440)


def rows(x, y, w, items, fill):
    for i, (left, right) in enumerate(items):
        d.box(x, y + 28 * i, w, 28, fill=fill)
        d.text(x + 10, y + 28 * i + 14, left, size=13, anchor="start")
        d.text(x + w - 10, y + 28 * i + 14, right, size=13, anchor="end", mono=True, color=RED)


d.text(20, 20, "main.o", bold=True, anchor="start")
d.text(260, 20, "gap", size=12, anchor="end", color=RED)
rows(20, 34, 250, [("0: main", ""), ("counter = 5", "00 00 00 00"), ("call add", "00 00 00 00")], PALE["blue"])
d.text(20, 134, "needs: counter, add", size=13, anchor="start", italic=True)
d.text(20, 200, "util.o", bold=True, anchor="start")
rows(20, 214, 250, [("0: add", ""), ("load counter", "00 00 00 00"), ("store counter", "00 00 00 00")], PALE["ochre"])
rows(20, 314, 250, [("0: counter = 1", "")], PALE["green"])
d.text(20, 358, "defines: add, counter", size=13, anchor="start", italic=True)
d.line([(290, 200), (350, 200)], arrow=True, lw=3)
d.text(320, 180, "link", bold=True)
d.text(450, 20, "executable", bold=True, anchor="start")
rows(450, 34, 230, [("main", ""), ("counter = 5", val(COUNTER, -8, MAIN + 6)), ("call add", val(ADD, -4, MAIN + 20))], PALE["blue"])
rows(450, 118, 230, [("add", ""), ("load counter", val(COUNTER, -4, ADD + 4)), ("store counter", val(COUNTER, -4, ADD + 10))], PALE["ochre"])
rows(450, 314, 230, [("counter = 1", "")], PALE["green"])
for y, a in ((48, MAIN), (132, ADD), (328, COUNTER)):
    d.text(442, y, hex(a), size=13, anchor="end", mono=True)
d.text(565, 258, "unused addresses", size=13, italic=True)
d.line([(680, 104), (700, 104), (700, 132), (684, 132)], color=BLUE, arrow=True)
for y, x in ((76, 740), (160, 726), (188, 712)):
    d.line([(680, y), (x, y), (x, 328), (684, 328)], color=RED, arrow=True, dash="5 3")
d.text(20, 400, "Solid arrow: distance within the code. Dashed arrows: distance from code to data.", size=13, anchor="start")
d.save(__file__)
