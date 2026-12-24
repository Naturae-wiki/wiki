"""Processor time per 4096-byte block for four input methods, computed from the example costs.
Used by computer-architecture/processors/interrupts-and-input-output."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

WORDS, COPY, INT, SETUP = 4096 // 8, 0.1, 2.0, 1.0
ARRIVAL = 4096 / 40  # microseconds at 40 MB/s
rows = [("polling", ARRIVAL), ("interrupt per word", WORDS * INT),
        ("interrupt per block, copy", INT + WORDS * COPY), ("DMA", SETUP + INT)]
d = Diagram(720, 270)
X, S = 210, 3.4
end = X + ARRIVAL * S
d.text(X, 24, "processor time per block (microseconds)", anchor="start", bold=True)
for i, (name, t) in enumerate(rows):
    y = 50 + i * 42
    w = min(t, 130) * S
    d.text(X - 12, y + 13, name, anchor="end")
    d.box(X, y, w, 26, fill=PALE["red" if t > ARRIVAL else "blue"], stroke=RED if t > ARRIVAL else BLUE)
    if t > 130:
        for k in (0, 7):
            d.line([(X + w - 40 + k, y + 32), (X + w - 32 + k, y - 6)], color=INK)
            d.shapes.append(d.lines.pop())
    d.text(X + w + 8, y + 13, f"{t:g}", anchor="start", bold=True)
d.line([(end, 40), (end, 228)], color=GREY, dash="5 4")
d.text(end, 244, f"block has arrived: {ARRIVAL:g}", size=13)
d.text(X, 228, "0", size=13)
d.save(__file__)
