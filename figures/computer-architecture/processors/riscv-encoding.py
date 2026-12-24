"""The six RV32I words of the array-sum loop, computed from their fields and drawn field by field.
Used by computer-architecture/processors/instruction-sets-and-assembly-language."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, PALE

R, I, B = "R", "I", "B"
PROGRAM = [("addi x12, x0, 0", I, 0b0010011, 0, 12, 0, 0),      # op, funct3, rd, rs1, rs2 or immediate
           ("lw x13, 0(x10)", I, 0b0000011, 2, 13, 10, 0),
           ("add x12, x12, x13", R, 0b0110011, 0, 12, 12, 13),
           ("addi x10, x10, 4", I, 0b0010011, 0, 10, 10, 4),
           ("addi x11, x11, -1", I, 0b0010011, 0, 11, 11, -1),
           ("bne x11, x0, loop", B, 0b1100011, 1, -16, 11, 0)]
EXPECTED = [0x00000613, 0x00052683, 0x00D60633, 0x00450513, 0xFFF58593, 0xFE0598E3]


def fields(fmt, op, f3, rd, rs1, last):
    """(value, width, name) from bit 31 down to bit 0."""
    tail = [(rs1, 5, "rs1"), (f3, 3, "funct3")]
    if fmt == R:
        return [(0, 7, "funct7"), (last, 5, "rs2"), *tail, (rd, 5, "rd"), (op, 7, "opcode")]
    if fmt == I:
        return [(last & 0xFFF, 12, "immediate"), *tail, (rd, 5, "rd"), (op, 7, "opcode")]
    d = rd & 0x1FFF
    return [((d >> 12) << 6 | d >> 5 & 63, 7, "distance"), (last, 5, "rs2"), *tail,
            ((d >> 1 & 15) << 1 | d >> 11 & 1, 5, "distance"), (op, 7, "opcode")]


COLOUR = {"immediate": PALE["ochre"], "distance": PALE["ochre"], "rs1": PALE["blue"], "rs2": PALE["blue"],
          "rd": PALE["green"], "opcode": PALE["grey"], "funct3": "#ffffff", "funct7": "#ffffff"}
X0, W = 215, 15.5
d = Diagram(830, 420)
for b in (31, 25, 20, 15, 12, 7, 0):
    d.text(X0 + (31 - b + 0.5) * W, 40, b, size=12)
d.text(20, 40, "address and instruction", size=13, anchor="start", bold=True)
d.text(765, 40, "word", size=13, bold=True)
for n, (asm, fmt, *rest) in enumerate(PROGRAM):
    y, bit, word = 58 + 59 * n, 0, 0
    d.text(20, y + 16, f"{4 * n:>2}  {asm}", size=13, anchor="start", mono=True)
    d.text(195, y + 16, fmt, size=13, bold=True)
    for value, width, name in fields(fmt, *rest):
        d.box(X0 + bit * W, y, width * W, 32, fill=COLOUR[name])
        for j, c in enumerate(f"{value:0{width}b}"):
            d.text(X0 + (bit + j + 0.5) * W, y + 16, c, size=13, mono=True)
        d.text(X0 + (bit + width / 2) * W, y + 42, name, size=12)
        bit += width
        word = word << width | value
    assert bit == 32 and word == EXPECTED[n]
    d.text(765, y + 16, f"{word:08X}", size=13, mono=True)
d.save(__file__)
