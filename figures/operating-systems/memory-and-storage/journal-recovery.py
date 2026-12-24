"""Order of writes when a journaling file system appends a block, and what recovery does after a crash in
each interval. Used by operating-systems/memory-and-storage/file-systems."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, GREY, RED, GREEN, PALE

d = Diagram(720, 250)
steps = [("data block\nin place", "grey"), ("copies of inode\nand bitmap\nin the journal", "ochre"),
         ("commit\nrecord", "red"), ("inode and\nbitmap\nin place", "blue"), ("journal\nspace\nreleased", "grey")]
x, W, G = 20, 116, 24
for i, (s, c) in enumerate(steps):
    d.box(x + i * (W + G), 30, W, 66, s, size=13, fill=PALE[c], bold=i == 2, lw=3 if i == 2 else 1.5)
    if i:
        d.line([(x + i * (W + G) - G, 63), (x + i * (W + G), 63)], arrow=True)
d.text(20, 14, "writes, in order", anchor="start", bold=True, size=13)
cut = x + 3 * (W + G) - G / 2
d.line([(cut, 14), (cut, 215)], color=RED, lw=2, dash="6 4")
d.line([(20, 130), (cut - 8, 130)], color=GREY, lw=4)
d.line([(cut + 8, 130), (696, 130)], color=GREEN, lw=4)
d.text((20 + cut) / 2, 152, "crash here: no valid commit record", size=13, bold=True)
d.text((20 + cut) / 2, 174, "recovery ignores the copies", size=13)
d.text((20 + cut) / 2, 196, "the file has its old length", size=13)
r = (cut + 696) / 2
d.text(r, 152, "crash here: commit record found", size=13, bold=True)
d.text(r, 174, "recovery writes the copies in place", size=13)
d.text(r, 196, "the file has its new length", size=13)
d.text(cut, 234, "the change happens at this instant", size=13, color=RED)
d.save(__file__)
