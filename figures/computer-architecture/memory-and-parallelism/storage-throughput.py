"""Effective speed against request size, R(s) = s / (t0 + s/r), for the disc (12.17 ms, 150 MB/s)
and the flash drive (80 us, 3 GB/s) of the page computer-architecture/memory-and-parallelism/storage-devices."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, BLUE, GREY

d = Diagram(660, 380)
lo, hi = 12, 30                 # log2 of the request size: 4 KiB to 1 GiB
ylo, yhi = -1, 4                # log10 of MB/s
sizes = [(12, "4 KiB"), (16, "64 KiB"), (20, "1 MiB"), (24, "16 MiB"), (28, "256 MiB")]
at = d.axes(75, 310, 545, 260, [((k - lo) / (hi - lo), s) for k, s in sizes],
            [((k - ylo) / (yhi - ylo), s) for k, s in zip(range(-1, 5), ("0.1", "1", "10", "100", "1000", "10 000"))],
            "size of each request", "speed obtained (MB/s)", size=13)


def speed(log2s, t0, rate):
    s = 2 ** log2s / 1e6        # MB
    return s / (t0 + s / rate)


def pos(k, v):
    return at((k - lo) / (hi - lo), (math.log10(v) - ylo) / (yhi - ylo))


for t0, rate, color, dash in ((60 / 7200 / 2 + 0.008, 150, RED, None), (80e-6, 3000, BLUE, "8 4")):
    d.line([pos(k / 4, speed(k / 4, t0, rate)) for k in range(4 * lo, 4 * hi + 1)], color=color, lw=2.5, dash=dash)
    k = math.log2(t0 * rate * 1e6)
    d.node(*pos(k, speed(k, t0, rate)), r=5, fill=color, stroke=color)
    x, y = pos(12, speed(12, t0, rate))
    d.text(x + 14, y + (6 if rate == 150 else 14), f"{speed(12, t0, rate):.2g} MB/s", size=13, color=color, anchor="start")
d.text(*pos(23.6, 32), "magnetic disc", color=RED, bold=True, anchor="start")
d.text(*pos(22.5, 900), "flash drive", color=BLUE, bold=True, anchor="start")
d.save(__file__)
