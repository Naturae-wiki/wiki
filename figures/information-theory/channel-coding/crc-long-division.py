"""Long division modulo 2 of 110101000 by 1011: computing the CRC of 110101, step by step.
Used by information-theory/channel-coding/cyclic-redundancy-check."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

M, G = "110101", "1011"
k = len(G) - 1
bits = [int(c) for c in M + "0" * k]
steps = []
for i in range(len(M)):
    before = bits[i:i + k + 1]
    use = before[0]
    if use:
        bits[i:i + k + 1] = [a ^ int(b) for a, b in zip(before, G)]
        steps.append((i, before))
rem = bits[-k:]
quot = {i for i, _ in steps}

W, H, X, Y = 36, 27, 60, 46
d = Diagram(660, Y + H * (2 * len(steps) + 2) + 16)
at = lambda col, row: (X + (col + .5) * W, Y + (row + .5) * H)
for c, b in enumerate(M + "0" * k):
    d.box(X + c * W, Y, W, H, fill=PALE["blue"] if c < len(M) else PALE["ochre"], stroke="none")
    d.text(*at(c, 0), b, mono=True, size=17)
d.text(X + len(M) * W / 2, 26, "message", size=13); d.text(X + (len(M) + k / 2) * W, 26, "k = 3 zeros", size=13)
for r, (i, before) in enumerate(steps):
    if r:
        for j, b in enumerate(before):
            d.text(*at(i + j, 2 * r), b, mono=True, size=17)
    for j, b in enumerate(G):
        d.text(*at(i + j, 2 * r + 1), b, mono=True, size=17, color=RED)
    y = Y + (2 * r + 2) * H - 1
    d.line([(X + i * W + 4, y), (X + (i + k + 1) * W - 4, y)], lw=1.2)
    p = len(M) + k - 1 - i - k
    d.text(X + 9 * W + 24, at(0, 2 * r + 1)[1], f"add the divisor times x{'⁰¹²³⁴⁵⁶⁷⁸'[p]}", anchor="start", size=13, color=RED)
last = 2 * len(steps)
for j, b in enumerate(rem):
    c = len(M) + j
    d.box(X + c * W, Y + last * H + 2, W, H, fill=PALE["green"])
    d.text(at(c, last)[0], at(c, last)[1] + 2, b, mono=True, size=17, bold=True)
d.text(X + 9 * W + 24, at(0, last)[1] + 2, "remainder: the CRC", anchor="start", size=13, bold=True)
d.save(__file__)
