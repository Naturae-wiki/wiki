"""Two logic cells configured as a detector of 101: LUT contents from the transition table.
Used by computer-architecture/processors/programmable-logic."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

STEP = {"": ("", "1"), "1": ("10", "1"), "10": ("", "101"), "101": ("10", "1")}
CODE = {"": 0, "1": 1, "10": 2, "101": 3}
table = [CODE[STEP[s][x]] for s in STEP for x in (0, 1)]
assert table == [0, 1, 2, 1, 0, 3, 2, 1]
d = Diagram(720, 400)
Y = {1: 60, 0: 230}
for bit in (1, 0):
    y = Y[bit]
    d.box(200, y - 28, 420, 146, stroke=GREY, dash="5 4")
    d.text(612, y - 14, f"logic cell {2 - bit}", anchor="end", size=13)
    d.text(300, y - 14, f"LUT for D{bit}", size=13, bold=True)
    for a, s in enumerate(table):
        v = s >> bit & 1
        d.box(215 + a * 22, y + 16, 22, 26, v, fill=PALE["ochre"] if v else "#ffffff")
        d.text(226 + a * 22, y + 6, a, size=12, color=GREY)
    d.box(215, y + 58, 176, 30, "select by address", fill=PALE["blue"], size=13)
    for a in range(8):
        d.line([(226 + a * 22, y + 42), (226 + a * 22, y + 58)], color=GREY, lw=1)
    d.line([(391, y + 73), (470, y + 73)], arrow=True)
    d.text(430, y + 61, f"D{bit}", size=13)
    d.box(470, y + 45, 80, 56, "flip-flop", fill=PALE["green"], size=13)
    d.line([(550, y + 73), (670, y + 73)], arrow=True)
    d.text(684, y + 73, f"Q{bit}", bold=True)
    d.line([(110, y + 73), (215, y + 73)], arrow=True)
d.line([(110, 133), (110, 303)], lw=3)
d.text(100, 200, "Q1", anchor="end")
d.text(100, 218, "Q0", anchor="end")
d.text(100, 236, "x", anchor="end")
# feedback of the state
d.line([(640, 133), (640, 375), (110, 375), (110, 303)], dash="4 3")
d.line([(640, 303), (640, 375)], dash="4 3")
d.text(375, 388, "the state returns to the address of both tables", size=13)
d.text(110, 18, "small numbers: address 4·Q1 + 2·Q0 + x", anchor="start", size=13)
d.save(__file__)
