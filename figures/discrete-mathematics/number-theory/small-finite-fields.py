"""Left: multiplication modulo 4 and in the field with 4 elements. Right: the cycle of the powers of x
in the field with 8 elements, modulo x^3 + x + 1. All products are computed.
Used by discrete-mathematics/number-theory/finite-fields."""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE


def mul(a, b, f, n):
    r = 0
    while b:
        r ^= a if b & 1 else 0
        a, b = a << 1, b >> 1
        a ^= f if a >> n else 0
    return r


d = Diagram(800, 340)
C, H = 40, 34
for x0, title, fn, name in [(50, "Integers mod 4", lambda a, b: a * b % 4, str),
                            (265, "Field with 4 elements", lambda a, b: mul(a, b, 0b111, 2),
                             lambda a: format(a, "02b"))]:
    y0 = 105
    d.text(x0 - 36, 30, title, anchor="start", bold=True)
    d.text(x0 - 18, y0 - 16, "×")
    for i in range(4):
        d.text(x0 + (i + .5) * C, y0 - 16, name(i), bold=True)
        d.text(x0 - 18, y0 + (i + .5) * H, name(i), bold=True)
        for j in range(4):
            v = fn(i, j)
            d.box(x0 + j * C, y0 + i * H, C, H, name(v), fill=PALE["blue"] if v == 1 else "#ffffff", bold=v == 1)
d.text(130, 262, "row 2 has no 1:")
d.text(130, 281, "2 has no inverse")
d.text(345, 262, "rows 01, 10, 11")
d.text(345, 281, "each contain 01")

d.text(485, 30, "Powers of x, field with 8 elements", anchor="start", bold=True)
cx, cy, R = 630, 190, 100
P = [(cx + R * sin(2 * pi * i / 7), cy - R * cos(2 * pi * i / 7)) for i in range(7)]
a = 1
SUP = "⁰¹²³⁴⁵⁶"
for i in range(7):
    d.node(*P[i], format(a, "03b"), r=21, fill=PALE["blue"] if a == 1 else "#ffffff")
    d.edge(P[i], P[(i + 1) % 7], arrow=True, r=21, bend=6)
    q = (cx + (R + 36) * sin(2 * pi * i / 7), cy - (R + 33) * cos(2 * pi * i / 7))
    d.text(*q, "x" + SUP[i], italic=True)
    a = mul(a, 2, 0b1011, 3)
d.text(cx, cy - 10, "arrow:")
d.text(cx, cy + 10, "times x")
d.save(__file__)
