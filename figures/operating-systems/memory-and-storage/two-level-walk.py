"""Translation of the virtual address 0x00402ABC with a two-level page table (10 + 10 + 12 bits); all numbers are computed
from the address and the table contents. Page operating-systems/memory-and-storage/virtual-memory-and-paging."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, RED, BLUE, GREEN, GREY

VA, ROOT, SECOND, FRAME = 0x00402ABC, 0x80, 0x93, 0x1D7
i1, i0, off = VA >> 22, VA >> 12 & 0x3FF, VA & 0xFFF
a1, a0, pa = (ROOT << 12) + 4 * i1, (SECOND << 12) + 4 * i0, (FRAME << 12) + off
print(i1, i0, hex(off), hex(a1), hex(a0), hex(pa))
d = Diagram(720, 370)
X, W = 90, 540
d.text(X - 10, 45, "virtual", size=13, anchor="end")
x = X
centres = []
for bits, v, fill, name in ((10, i1, PALE["ochre"], f"root index {i1}"), (10, i0, PALE["blue"], f"second index {i0}"),
                            (12, off, PALE["green"], f"offset 0x{off:X}")):
    w = W * bits / 32
    d.box(x, 30, w, 30, f"{v:0{bits}b}", fill=fill, mono=True, size=14)
    d.text(x + w / 2, 16, name, size=13)
    centres.append(x + w / 2)
    x += w
for cx, title, frame, idx, content, fill in ((centres[0], "root table", ROOT, i1, SECOND, PALE["ochre"]),
                                             (centres[1] + 45, "second-level table", SECOND, i0, FRAME, PALE["blue"])):
    d.text(cx, 118, title, size=13, bold=True)
    d.text(cx, 134, f"in frame 0x{frame:X}", size=12)
    for r in range(4):
        d.box(cx - 55, 146 + r * 28, 110, 28, f"frame 0x{content:X}" if r == idx else "", fill=fill if r == idx else "#ffffff",
              size=13)
        d.text(cx - 62, 160 + r * 28, r, size=12, anchor="end")
    d.text(cx, 270, "... up to 1023", size=12, color=GREY)
c0, c1 = centres[0], centres[1] + 45
y1, y0 = 160 + i1 * 28, 160 + i0 * 28
d.line([(centres[0] - 72, 61), (centres[0] - 72, 90), (22, 90), (22, y1), (c0 - 76, y1)], color=RED, lw=2, arrow=True)
d.line([(c0 + 56, y1), (c0 + 88, y1), (c0 + 88, 134), (c1 - 52, 134)], color=RED, lw=2, arrow=True)
d.line([(centres[1] - 60, 61), (centres[1] - 60, 90), (c1 + 72, 90), (c1 + 72, y0), (c1 + 56, y0)], color=BLUE, lw=2, arrow=True)
PX = 420
d.box(PX, 316, 100, 30, f"0x{FRAME:X}", fill=PALE["blue"], mono=True)
d.box(PX + 100, 316, 110, 30, f"0x{off:X}", fill=PALE["green"], mono=True)
d.text(PX - 10, 331, f"physical 0x{pa:X}:", size=13, anchor="end")
d.line([(c1 + 56, y0 + 9), (PX + 50, y0 + 9), (PX + 50, 315)], color=BLUE, lw=2, arrow=True)
d.line([(centres[2] + 20, 61), (centres[2] + 20, 315)], color=GREEN, lw=2, arrow=True)
d.text(centres[2] + 30, 190, "copied", size=13, color=GREEN, anchor="start")
d.text(centres[2] + 30, 206, "unchanged", size=13, color=GREEN, anchor="start")
d.save(__file__)
