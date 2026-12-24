"""Bytes of a message encrypted by exclusive or with a random key, altered in transit and decrypted.
Used by the page Security goals and attack models. The key bytes were drawn once and are fixed here."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, GREY, PALE

plain = b"PAY 0100"
key = bytes.fromhex("8e2bd147f3095ca6")
cipher = bytes(p ^ k for p, k in zip(plain, key))
change = bytes([0, 0, 0, 0, ord("0") ^ ord("9"), 0, 0, 0])
altered = bytes(c ^ x for c, x in zip(cipher, change))
result = bytes(c ^ k for c, k in zip(altered, key))
assert result == b"PAY 9100"

d = Diagram(720, 410)
X, W, H = 210, 46, 32


def row(y, name, data, chars=False, fill="#ffffff"):
    d.text(X - 14, y + H / 2, name, size=14, anchor="end")
    d.cells(X, y, [f"{b:02x}" for b in data], w=W, h=H, fills={i: PALE["red"] if i == 4 else fill for i in range(8)},
            mono=True)
    if chars:
        for i, b in enumerate(data):
            d.text(X + (i + .5) * W, y - 11, "space" if b == 32 else chr(b), size=12 if b == 32 else 14, bold=b != 32)


row(30, "plaintext", plain, True)
row(68, "⊕ key", key, fill=PALE["grey"])
row(106, "= ciphertext", cipher, fill=PALE["blue"])
row(174, "⊕ change", change)
row(212, "= altered ciphertext", altered, fill=PALE["blue"])
row(280, "⊕ key", key, fill=PALE["grey"])
row(338, "= plaintext read", result, True)
for y, s, c in ((84, "Alice", INK), (209, "Mallory", RED), (325, "Bob", INK)):
    d.text(X + 8 * W + 24, y, s, size=15, bold=True, color=c, anchor="start")
for y in (154, 262):
    d.line([(20, y), (700, y)], color=GREY, dash="5 4", lw=1)
d.text(20, 392, "Bytes in hexadecimal; the fifth byte, shaded red, is the one changed.", size=13, anchor="start")
d.save(__file__)
