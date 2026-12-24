"""The number 2026: repeated division by 2 gives its bits, groups of four bits give its hexadecimal digits.
Used by computer-architecture/digital-logic/binary-and-hexadecimal-numbers."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

N = 2026
d = Diagram(760, 330)
n, steps = N, []
while n:
    steps.append((n, n // 2, n % 2))
    n //= 2
d.text(105, 18, "divide by 2", bold=True)
d.text(222, 18, "remainder", bold=True)
for i, (a, q, r) in enumerate(steps):
    y = 42 + i * 25
    d.text(150, y, f"{a} = 2 × {q} +", anchor="end")
    d.box(210, y - 11, 24, 22, r, fill=PALE["ochre"] if r else "#ffffff")
d.line([(262, 42 + 25 * (len(steps) - 1)), (262, 36)], arrow=True)
d.text(272, 60, "read", anchor="start", size=13)
d.text(272, 76, "upwards", anchor="start", size=13)
bits = f"{N:012b}"
x0, w = 352, 32
for k in range(3):
    d.cells(x0 + k * 4 * w + k * 6, 110, bits[4 * k:4 * k + 4], w=w,
            fills={j: PALE["ochre"] for j in range(4) if bits[4 * k + j] == "1"})
    for j in range(4):
        d.text(x0 + (4 * k + j) * w + k * 6 + w / 2, 96, 2 ** (11 - 4 * k - j), size=12, color=GREY)
    cx = x0 + (4 * k + 2) * w + 6 * k
    v = int(bits[4 * k:4 * k + 4], 2)
    d.line([(cx, 148), (cx, 178)], arrow=True)
    d.box(cx - 24, 182, 48, 38, f"{v:X}", fill=PALE["blue"], size=20, bold=True)
    d.text(cx, 238, f"value {v}, weight {16 ** (2 - k)}", size=12)
d.text(x0 + 6 * w + 6, 66, "place values", color=GREY, size=13)
d.text(x0 + 6 * w + 6, 278, " + ".join(f"{int(c, 16)} × {16 ** (2 - k)}" for k, c in enumerate(f"{N:X}")) + f" = {N}")
d.save(__file__)
