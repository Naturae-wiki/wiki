"""The three parity checks of the (7, 4) Hamming code applied to a word with one flipped bit; the failed
checks spell the position in binary. Used by information-theory/channel-coding/linear-codes-and-hamming-codes."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

sent = [0, 1, 1, 0, 0, 1, 1]
flip = 6
got = [b ^ (i == flip) for i, b in enumerate(sent, 1)]
d = Diagram(700, 330)
X, W = 130, 52
cx = lambda i: X + (i - .5) * W
d.text(X - 14, 24, "position", anchor="end", size=13)
d.text(X - 14, 62, "sent", anchor="end", size=13)
d.text(X - 14, 104, "received", anchor="end", size=13)
for i in range(1, 8):
    d.text(cx(i), 24, i, bold=True)
    parity = i in (1, 2, 4)
    d.box(X + (i - 1) * W, 46, W, 32, sent[i - 1], fill=PALE["grey"] if parity else "#ffffff")
    bad = i == flip
    d.box(X + (i - 1) * W, 88, W, 32, int(got[i - 1]), fill=PALE["red"] if bad else PALE["grey"] if parity else "#ffffff",
          bold=bad)
d.text(X + 7 * W + 14, 62, "grey: parity bits", anchor="start", size=13)
d.text(X + 7 * W + 14, 104, "flipped in position 6", anchor="start", size=13, color=RED)
syndrome = 0
for r, q in enumerate((4, 2, 1)):
    y = 166 + 44 * r
    members = [i for i in range(1, 8) if i & q]
    parity = sum(got[i - 1] for i in members) % 2
    syndrome += q * parity
    d.text(X - 14, y, f"check {q}", anchor="end", size=13)
    d.line([(cx(members[0]), y), (cx(7), y)], color=GREY, lw=1.2)
    for i in members:
        d.node(cx(i), y, int(got[i - 1]), r=14, fill=PALE["red"] if i == flip else PALE["blue"])
    d.text(X + 7 * W + 14, y, f"ones: {sum(got[i - 1] for i in members)}, " + ("odd, fails, 1" if parity else "even, holds, 0"),
           anchor="start", size=13, bold=bool(parity))
assert syndrome == flip
d.text(X + 3.5 * W, 304, f"syndrome {syndrome:03b} in binary = position {syndrome}", bold=True)
d.save(__file__)
