"""The block map of the 5,000,000-byte file of the worked example: inode, indirect blocks and data blocks,
with the path to byte 4,500,000 computed and drawn thick. Used by
operating-systems/memory-and-storage/file-systems."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, PALE

SIZE, B, P, DIRECT = 5_000_000, 4096, 1024, 12
last = (SIZE - 1) // B
want = 4_500_000 // B
entry = want - DIRECT - P
assert 0 <= entry < P and last < DIRECT + P + P * P
first = DIRECT + P

d = Diagram(720, 400)
# inode
d.text(95, 22, "inode", bold=True)
rows = ["owner, permissions", f"size {SIZE:,}", "times, link count", "direct 0", "...", "direct 11",
        "single indirect", "double indirect", "triple: empty"]
for i, r in enumerate(rows):
    d.box(20, 38 + i * 32, 150, 32, r, size=13, fill=PALE["grey"] if i < 3 else "#ffffff",
          bold=i == 7)
mid = lambda i: 38 + i * 32 + 16
# data blocks
DX = 560
d.text(DX + 65, 22, "data blocks of the file", bold=True)


def data(y, label, hit=False):
    d.box(DX, y - 14, 130, 28, label, size=13, fill=PALE["ochre"] if hit else PALE["blue"], bold=hit,
          lw=2.5 if hit else 1.5)


data(60, "block 0")
d.text(DX + 65, 85, "...")
data(110, "block 11")
d.line([(170, mid(3)), (230, mid(3)), (230, 60), (DX, 60)], arrow=True)
d.line([(170, mid(5)), (250, mid(5)), (250, 110), (DX, 110)], arrow=True)


def table(x, y, title, entries, hit=None):
    d.text(x + 55, y - 12, title, size=13, bold=True)
    for i, e in enumerate(entries):
        d.box(x, y + i * 26, 110, 26, e, size=12, bold=i == hit)


table(400, 160, "indirect block", ["entry 0", "...", f"entry {P - 1}"])
data(173, f"block {DIRECT}")
data(225, f"block {DIRECT + P - 1}")
d.text(DX + 65, 199, "...")
d.line([(510, 173), (DX, 173)], arrow=True)
d.line([(510, 225), (DX, 225)], arrow=True)
d.line([(170, mid(6)), (270, mid(6)), (270, 173), (400, 173)], arrow=True)

table(230, 290, "double indirect", ["entry 0", "entry 1: empty", "..."], 0)
table(400, 290, "indirect block", ["entry 0", f"entry {entry}", f"entry {last - first}"], 1)
data(292, f"block {first}")
data(329, f"block {want}", True)
data(366, f"block {last}")
d.line([(170, mid(7)), (200, mid(7)), (200, 303), (230, 303)], color=RED, lw=3, arrow=True)
d.line([(340, 303), (400, 303)], color=RED, lw=3, arrow=True)
d.line([(510, 303), (DX, 295)], arrow=True)
d.line([(510, 329), (DX, 329)], color=RED, lw=3, arrow=True)
d.line([(510, 355), (DX, 364)], arrow=True)
d.save(__file__)
