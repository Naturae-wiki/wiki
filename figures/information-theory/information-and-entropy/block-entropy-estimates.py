"""Conditional entropy of the next symbol given k previous ones, estimated from samples of a two-state Markov
chain of two lengths, against the exact value. Used by information-theory/information-and-entropy/entropy-rate."""
import math
import random
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE


def sample(n, seed=1):
    rng = random.Random(seed)
    s, out = 0, []
    for _ in range(n):
        out.append(s)
        s = int(rng.random() < 0.1) if s == 0 else int(rng.random() < 0.5)
    return out


def estimate(x, k):
    pairs = Counter(tuple(x[i:i + k + 1]) for i in range(len(x) - k))
    past = Counter(tuple(x[i:i + k]) for i in range(len(x) - k))
    m = len(x) - k
    return -sum(c / m * math.log2(c / past[w[:k]]) for w, c in pairs.items())


def h2(p):
    return -p * math.log2(p) - (1 - p) * math.log2(1 - p)


if __name__ == "__main__":
    d = Diagram(640, 340)
    f = d.axes(70, 280, 520, 230, [(k / 12, k) for k in range(13)], [(v / .8, v) for v in (.2, .4, .6, .8)],
               "k, number of previous symbols used", "bits per symbol")
    rate = 5 / 6 * h2(.1) + 1 / 6
    exact = [f(0, h2(1 / 6) / .8), f(1 / 12, rate / .8), f(1, rate / .8)]
    d.line(exact, color=INK, lw=1.5, dash="7 4")
    d.text(f(1, 0)[0], f(0, rate / .8)[1] - 14, "exact: 0.557", anchor="end")
    for n, col, lab in ((200, RED, "from 200 symbols"), (100000, BLUE, "from 100,000 symbols")):
        x = sample(n)
        e = [estimate(x, k) for k in range(13)]
        print(n, [round(v, 3) for v in e])
        pts = [f(k / 12, v / .8) for k, v in enumerate(e)]
        d.line(pts, color=col, lw=2)
        for p in pts:
            d.node(*p, r=4, stroke=col, fill=col if n == 200 else "#ffffff")
        q = pts[7] if n == 200 else pts[4]
        d.text(q[0], q[1] + (24 if n == 200 else -20), lab, color=col, anchor="end" if n == 200 else "middle")
    d.save(__file__)
