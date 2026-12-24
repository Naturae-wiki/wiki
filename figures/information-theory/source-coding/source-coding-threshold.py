"""Error probability of the best fixed-length code against its rate, for a coin with P(1) = 0.1.
For a rate R the code names the 2^(nR) most probable sequences of n tosses; the error is the
probability of the rest. Used by information-theory/source-coding/source-coding-theorem."""
import sys
from math import comb, log2
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, GREY

P = 0.1
H = -P * log2(P) - (1 - P) * log2(1 - P)


def error(n, R):
    names = int(2 ** (n * R - int(n * R)) * 2**40) * 2 ** int(n * R) >> 40
    done = 0
    for k in range(n + 1):
        take = min(comb(n, k), names)
        done += take * 9 ** (n - k)
        names -= take
        if not names:
            break
    return (10**n - done) / 10**n


d = Diagram(640, 380)
at = d.axes(70, 320, 530, 260, [(i / 10, f"{i / 10:.1f}") for i in range(0, 11, 2)],
            [(i / 4, f"{i / 4:.2f}") for i in range(5)], "rate R (bits per toss)", "probability of error")
d.line([at(H, 0), at(H, 1.0)], color=GREY, dash="5 4")
d.text(at(H, 0)[0], 44, f"entropy H = {H:.3f}", size=13)
for n, color, dash, lw in ((10, GREEN, "2 4", 2), (100, BLUE, "8 4", 2), (1000, RED, None, 2.5)):
    d.line([at(i / 200, error(n, i / 200)) for i in range(201)], color=color, dash=dash, lw=lw)
for i, (n, color, dash, lw) in enumerate(((10, GREEN, "2 4", 2), (100, BLUE, "8 4", 2), (1000, RED, None, 2.5))):
    y = 100 + 24 * i
    d.line([(450, y), (490, y)], color=color, dash=dash, lw=lw)
    d.text(500, y, f"n = {n}", size=13, anchor="start")
d.save(__file__)
