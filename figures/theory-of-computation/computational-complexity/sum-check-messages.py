"""Messages of the sum-check protocol for (x1 or x2) and (not x2 or x3), modulo 13, computed by
interpolation. Used by theory-of-computation/computational-complexity/interactive-proofs."""
import sys
from itertools import product
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, BLUE, RED, GREEN, PALE

p, rs = 13, (5, 3, 6)


def g(a, b, c):
    return (a + b - a * b) * (1 - b + b * c) % p


def message(fixed):
    vals = [sum(g(*fixed, X, *rest) for rest in product((0, 1), repeat=2 - len(fixed))) % p for X in range(p)]
    return next(c for c in product(range(p), repeat=3)
                if all((c[0] + c[1] * X + c[2] * X * X) % p == vals[X] for X in range(p)))


def show(c):
    parts = [f"{'' if k == 1 and i else k}{['', 'X', 'X²'][i]}" for i, k in reversed(list(enumerate(c))) if k]
    return " + ".join(parts)


d = Diagram(720, 400)
L, R = 130, 430
for x, s in ((L, "Prover"), (R, "Verifier")):
    d.box(x - 50, 10, 100, 30, s, fill=PALE["blue" if x == L else "green"], r=6, bold=True)
    d.line([(x, 40), (x, 390)], dash="4 4")
y, claim = 65, sum(g(*v) for v in product((0, 1), repeat=3)) % p
d.line([(L, y), (R, y)], arrow=True)
d.text((L + R) / 2, y - 12, f"claim: the sum is {claim}", size=14)
for i, r in enumerate(rs):
    c = message(rs[:i])
    f = lambda X: (c[0] + c[1] * X + c[2] * X * X) % p
    y += 48
    d.line([(L, y), (R, y)], arrow=True, color=BLUE)
    d.text((L + R) / 2, y - 12, f"s{'₁₂₃'[i]}(X) = {show(c)}", size=14)
    assert (f(0) + f(1)) % p == claim
    d.text(R + 14, y, f"check {f(0)} + {f(1)} = {claim} (mod 13)", size=13, anchor="start")
    y += 42
    claim = f(r)
    if i < 2:
        d.line([(R, y), (L, y)], arrow=True, color=RED)
        d.text((L + R) / 2, y - 12, f"r{'₁₂₃'[i]} = {r}", size=14)
    d.text(R + 14, y, f"{'' if i < 2 else 'picks r₃ = 6; '}new claim s{'₁₂₃'[i]}({r}) = {claim}", size=13, anchor="start")
assert g(*rs) == claim
d.text(R + 14, y + 36, f"check g(5, 3, 6) = {claim}: accept", size=13, anchor="start", bold=True)
d.save(__file__)
