"""Probability of a collision among q digests of 16 bits: exact birthday product, simple upper bound
q(q-1)/2N, and the measured share of 2000 runs with SHA-256 cut to 16 bits.
Used by content/cryptography/symmetric-cryptography/cryptographic-hash-functions.md"""
import hashlib
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, GREY

N, QMAX, RUNS = 2**16, 800, 2000


def first_collision(run):
    seen, i = set(), 0
    while True:
        h = hashlib.sha256(f"{run}|{i}".encode()).digest()[:2]
        i += 1
        if h in seen:
            return i
        seen.add(h)


first = [first_collision(r) for r in range(RUNS)]
d = Diagram(680, 400)
at = d.axes(70, 340, 570, 280, [(q / QMAX, q) for q in range(0, 801, 100)],
            [(v / 4, f"{v / 4:.2f}") for v in range(5)],
            "number q of messages hashed", "probability of at least one collision")
exact, none = [], 1.0
for q in range(QMAX + 1):
    exact.append(1 - none)
    none *= 1 - q / N
d.line([at(q / QMAX, exact[q]) for q in range(0, QMAX + 1, 8)], color=BLUE, lw=2.5)
d.line([at(q / QMAX, q * (q - 1) / 2 / N) for q in range(1, 363, 8)], color=RED, lw=2, dash="7 4")
for q in range(50, 801, 50):
    x, y = at(q / QMAX, sum(f <= q for f in first) / RUNS)
    d.node(x, y, r=4, fill=OCHRE)
half = next(q for q in range(QMAX) if exact[q] >= .5)
d.line([at(0, .5), at(half / QMAX, .5), at(half / QMAX, 0)], color=GREY, dash="3 3")
d.text(at(half / QMAX, 0)[0] + 8, 322, f"q = {half}", anchor="start", size=13)
d.text(at(.40, .95)[0], at(0, .95)[1], "q(q − 1)/2N", color=RED, anchor="end", size=14)
d.text(at(.62, .76)[0], at(0, .76)[1], "exact, N = 65 536", color=BLUE, anchor="start", size=14)
x, y = at(.62, .62)
d.node(x + 5, y, r=4, fill=OCHRE)
d.text(x + 17, y, "measured, 2000 runs", anchor="start", size=14)
d.save(__file__)
