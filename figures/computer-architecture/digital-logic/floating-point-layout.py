"""Fields of the binary32 word for 0.1, and all numbers up to 4 of a toy format with 3 exponent
bits (bias 3) and 2 fraction bits. Used by floating-point-representation."""
import struct
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, BLUE, RED, GREY, PALE

d = Diagram(700, 330)
word = f"{int.from_bytes(struct.pack('>f', 0.1), 'big'):032b}"
W, X0, Y0 = 20, 30, 48
fills = {i: PALE["red"] if i == 0 else PALE["ochre"] if i < 9 else PALE["blue"] for i in range(32)}
d.text(X0, 20, "0.1 in binary32", bold=True, anchor="start")
d.cells(X0, Y0, word, w=W, h=28, fills=fills, mono=True)
E, F = int(word[1:9], 2), int(word[9:], 2)
for a, b, s in ((0, 1, "sign"), (1, 9, f"exponent E = {E}"), (9, 32, f"fraction F = {F}")):
    y = Y0 + 34
    d.line([(X0 + a * W + 2, y), (X0 + a * W + 2, y + 5), (X0 + b * W - 2, y + 5), (X0 + b * W - 2, y)], color=GREY)
    d.text(X0 + (a + b) / 2 * W, y + 18, s, size=13)
d.text(X0, 136, f"value = (1 + F / 2²³) × 2^(E − 127) = {struct.unpack('>f', struct.pack('>f', 0.1))[0]:.12f}",
       size=14, anchor="start")

w, t, B = 3, 2, 3
TOP, S, Y = 4, 155, 270
d.text(X0, 188, "Toy format: 3 exponent bits, 2 fraction bits", bold=True, anchor="start")
d.line([(X0, Y), (X0 + TOP * S + 12, Y)])
for e in range(2 ** w - 1):
    for f in range(2 ** t):
        v = f / 2 ** t * 2 ** (1 - B) if e == 0 else (1 + f / 2 ** t) * 2 ** (e - B)
        if v <= TOP:
            h = 14 if e == 0 else 30
            d.line([(X0 + v * S, Y - h), (X0 + v * S, Y)], color=RED if e == 0 else BLUE, lw=2)
for v in (0, .25, .5, 1, 2, 3, 4):
    d.text(X0 + v * S, Y + 16, f"{v:g}", size=13)
for a, b in ((.5, 1), (1, 2), (2, 4)):
    d.text(X0 + (a + b) / 2 * S, Y - 44, f"gap {a / 2 ** t:g}", size=13)
d.text(X0, Y + 40, "0 to 0.25: subnormal numbers, gap 0.0625", size=13, anchor="start", color=RED)
d.save(__file__)
