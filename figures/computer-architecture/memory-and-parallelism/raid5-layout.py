"""RAID 5 on four drives with rotating parity; the blocks of failed drive 1 recomputed.
Used by computer-architecture/memory-and-parallelism/raid."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

DATA = [[0b1011, 0b0110, 0b1100], [0b0101, 0b1110, 0b0011], [0b1000, 0b0001, 0b1111], [0b0010, 0b1101, 0b0100]]
d = Diagram(720, 300)
X, W = 90, 105
for k in range(4):
    d.text(X + k * W + 45, 24, f"drive {k}" + (" (failed)" if k == 1 else ""), size=13, bold=True,
           color=RED if k == 1 else INK)
d.text(620, 24, "drive 1 recomputed", size=13, bold=True)
for s, blocks in enumerate(DATA):
    y = 44 + s * 58
    row = list(blocks)
    row.insert(3 - s, blocks[0] ^ blocks[1] ^ blocks[2])
    d.text(X - 14, y + 20, f"stripe {s}", anchor="end", size=13)
    for k, v in enumerate(row):
        parity, bad = k == 3 - s, k == 1
        d.box(X + k * W, y, 90, 40, ("P " if parity else "") + f"{v:04b}",
              fill="#ffffff" if bad else PALE["ochre" if parity else "blue"], stroke=RED if bad else INK,
              dash="5 3" if bad else None, color=GREY if bad else INK)
    r = row[0] ^ row[2] ^ row[3]
    assert r == row[1]
    d.line([(X + 4 * W - 8, y + 20), (560, y + 20)], arrow=True)
    d.box(565, y, 110, 40, ("P " if 3 - s == 1 else "") + f"{r:04b}", fill=PALE["green"], stroke=GREEN, bold=True)
d.text(360, 286, "P marks the parity block: the exclusive or of the three data blocks in its stripe", size=13)
d.save(__file__)
