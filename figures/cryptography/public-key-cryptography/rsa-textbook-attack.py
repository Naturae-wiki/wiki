"""Textbook RSA with n = 253, e = 3, d = 147: an ordinary encryption of 9, and the attack that has a harmless-looking
multiple of the ciphertext decrypted. All values computed here.
Used by content/cryptography/public-key-cryptography/rsa-cryptosystem.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, PALE

n, e, d_ = 11 * 23, 3, pow(3, -1, 220)
m, s = 9, 2
c = pow(m, e, n)
c2 = c * pow(s, e, n) % n
m2 = pow(c2, d_, n)
assert m2 == s * m % n and m2 * pow(s, -1, n) % n == m

d = Diagram(760, 330)
X = {"Sender": 100, "Attacker": 380, "Key owner": 660}
for name, x in X.items():
    d.text(x, 22, name, size=16, bold=True)
    d.line([(x, 40), (x, 310)], dash="4 4", lw=1)
d.box(20, 48, 160, 34, f"message {m}", fill=PALE["blue"])
d.box(570, 48, 180, 34, f"private exponent {d_}", fill=PALE["blue"])


def msg(y, x0, x1, label, color=INK):
    d.line([(x0, y), (x1, y)], arrow=True, color=color)
    lx = (x0 + x1) / 2 if abs(x1 - x0) < 300 else (X["Attacker"] + X["Key owner"]) / 2
    d.text(lx, y - 13, label, size=13, color=color)


msg(118, 100, 660, f"c = {m}³ mod {n} = {c}")
d.box(285, 140, 190, 36, f"{c} · {s}³ mod {n} = {c2}", fill="#ffffff", size=13)
msg(206, 380, 660, f"please decrypt {c2}", RED)
d.box(570, 216, 180, 30, f"{c2}^{d_} mod {n} = {m2}", fill="#ffffff", size=13)
msg(274, 660, 380, f"{m2}", RED)
d.box(285, 284, 190, 32, f"{m2} · {s}⁻¹ = {m2 * pow(s, -1, n) % n}", fill=PALE["red"], size=14)
d.save(__file__)
