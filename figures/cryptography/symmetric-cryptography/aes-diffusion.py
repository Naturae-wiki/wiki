"""Real AES-128 on the FIPS 197 example key and block, encrypted twice with one input bit changed: the XOR of the two
states after each step of the first two rounds, computed here. Shows how one byte spreads to all sixteen.
Used by content/cryptography/symmetric-cryptography/block-ciphers-and-aes.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, GREY, PALE


def mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a = a << 1 ^ (0x11B if a & 0x80 else 0)
        b >>= 1
    return r


def sbox(a):
    x = next((b for b in range(256) if mul(a, b) == 1), 0)
    v = x * 0x101
    return (x ^ v >> 4 ^ v >> 5 ^ v >> 6 ^ v >> 7) & 0xFF ^ 0x63


S = [sbox(a) for a in range(256)]


def mix(c):
    return [mul(2, c[i]) ^ mul(3, c[(i + 1) % 4]) ^ c[(i + 2) % 4] ^ c[(i + 3) % 4] for i in range(4)]


def round_keys(key):
    w, rc = [list(key[i:i + 4]) for i in range(0, 16, 4)], 1
    for i in range(4, 44):
        t = w[i - 1]
        if i % 4 == 0:
            t = [S[b] for b in t[1:] + t[:1]]
            t[0] ^= rc
            rc = mul(rc, 2)
        w.append([a ^ b for a, b in zip(w[i - 4], t)])
    return [sum(w[i:i + 4], []) for i in range(0, 44, 4)]


def trace(block, keys):
    """States after the first key addition and after every step of every round."""
    s = [a ^ b for a, b in zip(block, keys[0])]
    out = [s]
    for r in range(1, 11):
        s = [S[b] for b in s]
        out.append(s)
        s = [s[(i + 4 * (i % 4)) % 16] for i in range(16)]
        out.append(s)
        if r < 10:
            s = sum((mix(s[c:c + 4]) for c in range(0, 16, 4)), [])
        s = [a ^ b for a, b in zip(s, keys[r])]
        out.append(s)
    return out


keys = round_keys(bytes(range(16)))
p = list(bytes.fromhex("00112233445566778899aabbccddeeff"))
A = trace(p, keys)
assert bytes(A[-1]).hex() == "69c4e0d86a7b0430d8cdb78070b4c55a"  # FIPS 197, appendix C.1
B = trace([p[0] ^ 1] + p[1:], keys)

titles = ["Input", "Round 1: SubBytes", "Round 1: ShiftRows", "Round 1: MixColumns",
          "Round 2: SubBytes", "Round 2: ShiftRows", "Round 2: MixColumns", "Round 3: MixColumns"]
steps = [0, 1, 2, 3, 4, 5, 6, 9]
d = Diagram(760, 440)
for n, (t, k) in enumerate(zip(titles, steps)):
    x, y = 24 + (n % 4) * 188, 44 + (n // 4) * 212
    diff = [a ^ b for a, b in zip(A[k], B[k])]
    d.text(x + 74, y - 18, t, size=14, bold=True)
    for i, v in enumerate(diff):
        d.box(x + 37 * (i // 4), y + 32 * (i % 4), 37, 32, f"{v:02x}" if v else "·",
              fill=PALE["ochre"] if v else "#ffffff", mono=True, color="#2b2724" if v else GREY)
    bits = sum(v.bit_count() for v in diff)
    d.text(x + 74, y + 146, f"{sum(v > 0 for v in diff)} of 16 bytes, {bits} bit{'s' if bits > 1 else ''}", size=13)
d.save(__file__)
