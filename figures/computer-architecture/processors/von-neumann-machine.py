"""The 16-word toy machine at its first fetch: registers, ALU, control, bus and memory contents.
Used by computer-architecture/processors/von-neumann-architecture."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

M = [0x1E, 0x68, 0x3D, 0x4E, 0x1F, 0x2C, 0x4F, 0x50, 0, 0, 0, 0, 3, 1, 4, 0]
OPS = ["HALT", "LOAD", "ADD", "SUB", "STORE", "JUMP", "JZ"]
DATA = {12: "number to add", 13: "constant one", 14: "additions left", 15: "sum"}

d = Diagram(765, 440)
d.box(20, 40, 300, 380, r=6)
d.text(170, 24, "processor", bold=True)
pc, ir = 0, M[0]
d.box(40, 70, 120, 44, f"PC = {pc}", fill=PALE["ochre"])
d.box(180, 70, 120, 44, f"IR = {ir:02X}", fill=PALE["ochre"])
d.box(40, 180, 260, 60, f"control unit\ndecodes {ir:02X}: {OPS[ir >> 4]} {ir & 15}", fill=PALE["blue"])
d.line([(240, 114), (240, 180)], arrow=True)
d.line([(100, 180), (100, 114)], arrow=True); d.text(108, 147, "add 1", size=12, anchor="start")
d.box(40, 330, 120, 44, "A = 0", fill=PALE["ochre"])
d.box(180, 330, 120, 44, "arithmetic\nlogic unit", fill=PALE["green"])
d.line([(160, 342), (180, 342)], arrow=True)
d.line([(180, 362), (160, 362)], arrow=True)
d.line([(240, 240), (240, 330)], arrow=True); d.text(232, 285, "operation", size=12, anchor="end")
# bus
d.line([(320, 92), (480, 92)], arrow=True, color=RED, lw=2.5)
d.text(400, 76, f"address {pc}", size=13)
d.line([(480, 150), (320, 150)], arrow=True, color=BLUE, lw=2.5)
d.text(400, 134, f"word {ir:02X}", size=13)
d.text(400, 172, "bus shared by", size=12); d.text(400, 188, "instructions and data", size=12)
# memory
d.text(600, 24, "memory", bold=True)
for i, w in enumerate(M):
    y = 40 + i * 23.75
    fill = PALE["red"] if i == pc else PALE["grey"] if i in DATA else "#ffffff"
    d.box(510, y, 44, 23.75, f"{w:02X}", fill=fill, size=13, mono=True)
    d.text(502, y + 12, i, size=12, anchor="end")
    note = DATA.get(i) or (f"{OPS[w >> 4]} {w & 15}" if i < 8 else "HALT" if i == 8 else "unused")
    d.text(564, y + 12, note, size=13, anchor="start")
for y0, y1, s in ((42, 252, "program"), (327, 418, "data")):
    d.line([(676, y0), (682, y0), (682, y1), (676, y1)])
    d.text(690, (y0 + y1) / 2, s, size=13, anchor="start")
d.save(__file__)
