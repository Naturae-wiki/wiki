"""Toy iterated hash f(s, b) = (s*s + b) mod 101 from state 7, keyed in two ways: key first (the tag is the
last state, so an attacker continues the chain) and nested as in HMAC (the inner state is never shown).
Used by content/cryptography/symmetric-cryptography/message-authentication-codes.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, PALE


def f(s, b):
    return (s * s + b) % 101


d = Diagram(720, 400)


def chain(x, y, start, blocks, secret, colours):
    """Boxes f joined by states; returns the final state and the x where the chain ends."""
    s = start
    d.text(x, y, s, bold=True)
    for (b, name), hide, col in zip(blocks, secret, colours):
        d.line([(x + 14, y), (x + 48, y)], arrow=True)
        d.box(x + 48, y - 18, 40, 36, "f", fill=PALE[col], italic=True)
        d.line([(x + 68, y - 48), (x + 68, y - 18)], arrow=True)
        d.text(x + 68, y - 58, name, size=13)
        s = f(s, b)
        d.line([(x + 88, y), (x + 112, y)], arrow=True)
        x += 128
        d.text(x, y, s, bold=True, color=RED if hide else INK)
    return s, x


d.text(20, 20, "Key first: tag = H(K, message)", anchor="start", bold=True)
t, x = chain(40, 100, 7, [(20, "K = 20"), (5, "5"), (9, "9")], [1, 1, 0], ["ochre", "blue", "blue"])
d.text(x, 128, "tag sent", size=13)
t2, x2 = chain(x, 100, t, [(30, "30, added")], [0], ["red"])
d.text(x2, 128, "forged tag", size=13, color=RED)

d.text(20, 190, "Nested, as in HMAC: tag = H(K₂, H(K₁, message))", anchor="start", bold=True)
i, x = chain(40, 270, 7, [(20, "K₁ = 20"), (5, "5"), (9, "9")], [1, 1, 1], ["ochre", "blue", "blue"])
d.text(x, 298, "inner digest, secret", size=13, color=RED)
o, x2 = chain(40, 370, 7, [(40, "K₂ = 40"), (i, f"{i}")], [1, 0], ["ochre", "green"])
d.text(x2 + 18, 370, "tag sent", size=13, anchor="start")
d.save(__file__)
assert (t, t2, i, o) == (67, 75, 67, 9)
