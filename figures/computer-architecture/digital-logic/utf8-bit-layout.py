"""Bits of four code points placed in their UTF-8 bytes. Used by character-encoding."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, GREY

ROWS = [("A", "A"), ("è", "è"), ("€", "€"), ("\U0001F600", "emoji")]
MARK = {1: [1], 2: [3, 2], 3: [4, 2, 2], 4: [5, 2, 2, 2]}
W, X0 = 15, 125
d = Diagram(X0 + 4 * (8 * W + 12) + 10, 372)
for r, (ch, name) in enumerate(ROWS):
    y = 20 + r * 90
    data = ch.encode("utf-8")
    d.text(14, y + 32, name, size=16, anchor="start", bold=True)
    d.text(14, y + 54, f"U+{ord(ch):04X}", size=13, anchor="start", mono=True)
    joined = ""
    for i, (byte, m) in enumerate(zip(data, MARK[len(data)])):
        x = X0 + i * (8 * W + 12)
        bits = f"{byte:08b}"
        joined += bits[m:]
        d.text(x + (m + (8 - m) / 2) * W, y + 8, bits[m:], size=14, mono=True)
        d.cells(x, y + 20, bits, w=W, h=26, size=14, mono=True, fills={k: PALE["ochre"] for k in range(m)})
        d.text(x + 4 * W, y + 58, f"{byte:02X}", size=14, bold=True, mono=True)
    assert int(joined, 2) == ord(ch)
    if r:
        d.line([(10, y - 9), (d.w - 10, y - 9)], color=GREY, lw=.6)
d.save(__file__)
