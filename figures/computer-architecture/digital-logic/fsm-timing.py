"""Waveforms of the Moore and Mealy detectors of 101 on the input 10101101, simulated.
Used by computer-architecture/digital-logic/finite-state-machines."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, GREY, PALE

bits = [1, 0, 1, 0, 1, 1, 0, 1, 0]          # one idle 0 at the end shows the last Moore answer
W, X0, H = 64, 130, 24
d = Diagram(X0 + W * len(bits) + 20, 300)
rows = {"clock": 50, "input x": 100, "Moore state": 150, "Moore z": 200, "Mealy z": 250}
for name, y in rows.items():
    d.text(X0 - 14, y, name, anchor="end", size=13)
s, moore, mealy, states, m = 0, [], [], [], 0
for x in bits:
    states.append(s); moore.append(int(s == 3))
    mealy.append(x & (m >> 1))
    q1, q0 = s >> 1, s & 1
    s = ((1 - x) & q0 | x & q1 & (1 - q0)) << 1 | x
    m = ((1 - x) & (m & 1)) << 1 | x
for i in range(len(bits) + 1):
    d.line([(X0 + i * W, 32), (X0 + i * W, 272)], color="#c9c3bb", lw=1, dash="3 4")


def wave(vals, y, color, lw=2, w=W):
    pts = []
    for i, v in enumerate(vals):
        yy = y + H / 2 - v * H
        pts += [(X0 + i * w, yy), (X0 + (i + 1) * w, yy)]
    d.line(pts, color=color, lw=lw)


wave([1, 0] * len(bits), rows["clock"], INK, 1.5, W / 2)
wave(bits, rows["input x"], INK)
wave(moore, rows["Moore z"], GREEN)
wave(mealy, rows["Mealy z"], RED)
for i, (b, st) in enumerate(zip(bits, states)):
    d.text(X0 + (i + .5) * W, rows["input x"] + (0 if b else -3), b, size=13)
    d.box(X0 + i * W + 2, rows["Moore state"] - 13, W - 4, 26, f"S{st}", fill=PALE["green"] if st == 3 else "#ffffff", size=13)
    d.text(X0 + (i + .5) * W, 18, f"{i + 1}", size=12)
d.text(X0 - 14, 18, "cycle", anchor="end", size=12)
d.save(__file__)
