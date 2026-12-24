"""Two generators as chains of states. (a) x -> 29x + 7 mod 101, where the output is the state and Eve
computes the parameters, the future and the past from three outputs. (b) A chain of SHA-256 values with
separate outputs, where a stolen state gives the future only. All values are computed here.
Used by cryptography/symmetric-cryptography/pseudorandom-generators."""
import hashlib
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, RED, GREY

P = 101
xs = [5]
for _ in range(5):
    xs.append((29 * xs[-1] + 7) % P)
seen = xs[1:4]
a = (seen[2] - seen[1]) * pow(seen[1] - seen[0], -1, P) % P
c = (seen[1] - a * seen[0]) % P
assert (a, c) == (29, 7) and (seen[0] - c) * pow(a, -1, P) % P == xs[0]
assert (a * seen[2] + c) % P == xs[4]

d = Diagram(760, 470)
d.text(16, 18, "(a) Linear congruential generator: the output is the state", bold=True, anchor="start")
X = [30 + 122 * i for i in range(6)]
for i, x in enumerate(xs):
    known = 1 <= i <= 3
    d.box(X[i], 60, 74, 38, x, fill=PALE["blue"] if known else PALE["red"], size=16, bold=known)
    d.text(X[i] + 37, 47, "seed" if i == 0 else f"output {i}", size=13)
    if i:
        d.line([(X[i - 1] + 74, 79), (X[i], 79)], arrow=True)
d.line([(X[1], 108), (X[1], 116), (X[3] + 74, 116), (X[3] + 74, 108)])
d.text((X[1] + X[3] + 74) / 2, 131, f"seen by Eve; they give a = {a}, c = {c}", size=13)
d.line([(X[1] - 8, 116), (X[0] + 37, 116), (X[0] + 37, 101)], arrow=True, color=RED, dash="5 3")
d.text(X[0] + 37, 131, "computed", size=13, color=RED)
d.line([(X[3] + 82, 116), (X[5] + 37, 116), (X[5] + 37, 101)], arrow=True, color=RED, dash="5 3")
d.text((X[4] + X[5] + 74) / 2, 131, "computed", size=13, color=RED)

d.text(16, 185, "(b) Hash chain: the state is never sent", bold=True, anchor="start")
s = b"seed"
X = [30 + 185 * i for i in range(4)]
for i in range(4):
    lost = i >= 2
    out = hashlib.sha256(b"\1" + s).hexdigest()[:8]
    name = "seed" if i == 0 else s.hex()[:8] + "..."
    fill = PALE["red"] if lost else "#ffffff"
    d.text(X[i] + 60, 225, f"state {i}", size=13)
    d.box(X[i], 238, 120, 38, name, mono=True, fill=fill, lw=3 if i == 2 else 1.5)
    d.line([(X[i] + 60, 276), (X[i] + 60, 336)], arrow=True)
    d.text(X[i] + 68, 306, "tag 1", size=13, anchor="start")
    d.box(X[i], 336, 120, 38, out + "...", mono=True, fill=fill)
    d.text(X[i] + 60, 388, f"output {i + 1}", size=13)
    if i:
        d.line([(X[i - 1] + 120, 257), (X[i], 257)], arrow=True)
        d.text(X[i] - 32, 243, "tag 0", size=13)
    s = hashlib.sha256(b"\0" + s).digest()
d.text(X[2] + 60, 208, "stolen", size=13, color=RED, bold=True)
d.line([(X[0], 404), (X[0], 412), (X[1] + 120, 412), (X[1] + 120, 404)])
d.text((X[0] + X[1] + 120) / 2, 430, "earlier values: the hash would have to be inverted", size=13)
d.line([(X[2], 404), (X[2], 412), (X[3] + 120, 412), (X[3] + 120, 404)], color=RED)
d.text((X[2] + X[3] + 120) / 2, 430, "known to the thief, and all later values", size=13, color=RED)
d.save(__file__)
