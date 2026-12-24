"""Pages of two processes mapped to page frames, with one shared frame and one page kept on the drive; the physical
address of 0x2ABC is computed for both. Page operating-systems/memory-and-storage/virtual-memory-and-paging."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, RED, BLUE, GREY, INK

P = {0: 6, 1: 3, 2: 5, 3: "drive"}
Q = {0: 2, 1: 3, 2: 1, 3: None}
for name, table in (("P", P), ("Q", Q)):
    print(name, hex(table[0x2ABC >> 12] << 12 | 0x2ABC & 0xFFF))
shared = set(P.values()) & set(Q.values())
d = Diagram(720, 370)
H, FY, PY = 34, 40, 74
owner = {f: "P" for f in P.values()} | {f: "Q" for f in Q.values()} | {f: "P and Q" for f in shared}
d.text(360, 20, "physical memory", size=14, bold=True)
for f in range(8):
    o = owner.get(f, "")
    fill = {"P": PALE["ochre"], "Q": PALE["blue"], "P and Q": PALE["green"]}.get(o, "#ffffff")
    d.box(300, FY + f * H, 120, H, f"frame {f}" + (f": {o}" if o else ""), fill=fill, size=13)
for name, table, x, side, col in (("P", P, 60, 1, RED), ("Q", Q, 560, -1, BLUE)):
    d.text(x + 50, PY - 20, f"process {name}", size=14, bold=True)
    for p, f in table.items():
        y = PY + p * 44
        d.box(x, y, 100, 34, f"page {p}", fill=PALE["ochre" if name == "P" else "blue"] if f is not None else "#ffffff",
              dash=None if isinstance(f, int) else "5 4", size=13)
        x0 = x + 100 if side == 1 else x
        if isinstance(f, int):
            d.line([(x0, y + 17), (299 if side == 1 else 421, FY + f * H + H / 2)], color=col, lw=1.8, arrow=True)
        elif f is None:
            d.text(x + 50, y + 48, "not mapped", size=13, color=GREY)
d.box(60, 300, 100, 34, "drive", fill=PALE["grey"], size=13)
d.line([(110, PY + 3 * 44 + 34), (110, 299)], color=RED, lw=1.8, dash="5 4", arrow=True)
d.text(120, 270, "not in memory", size=13, anchor="start", color=RED)
d.text(360, 345, "0x2ABC in P is 0x5ABC; 0x2ABC in Q is 0x1ABC", size=14)
d.save(__file__)
