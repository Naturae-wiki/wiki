"""The same three accounts stored with a plain hash and with a salted hash (SHA-256 cut to 32 bits so that it
fits), and the hash computations an attacker needs. Used by
content/cryptography/public-key-cryptography/password-storage.md"""
import hashlib
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, PALE

users = [("ada", "sunshine", "3f9a"), ("bob", "sunshine", "c210"), ("eve", "tr4in-9", "7be4")]


def h(s):
    return hashlib.sha256(s.encode()).hexdigest()[:8]


def table(x, y, widths, rows, marks=()):
    for i, row in enumerate(rows):
        cx = x
        for j, (w, v) in enumerate(zip(widths, row)):
            fill = PALE["grey"] if i == 0 else PALE["red"] if (i, j) in marks else "#ffffff"
            d.box(cx, y + 30 * i, w, 30, v, fill=fill, size=14, bold=i == 0, mono=i > 0 and j > 0)
            cx += w


d = Diagram(700, 270)
d.text(20, 20, "Plain hash", anchor="start", bold=True, size=15)
table(20, 40, [70, 180], [("user", "H(password)")] + [(u, h(p)) for u, p, s in users], {(1, 1), (2, 1)})
d.text(20, 185, "Equal digests show equal passwords.", anchor="start", color=RED)
d.text(20, 210, "One pass over D guesses", anchor="start")
d.text(20, 230, "tests every account: D hashes.", anchor="start")
d.text(330, 20, "Salted hash", anchor="start", bold=True, size=15)
table(330, 40, [70, 90, 190], [("user", "salt", "H(salt, password)")] + [(u, s, h(s + p)) for u, p, s in users])
d.text(330, 185, "Equal passwords look unrelated.", anchor="start")
d.text(330, 210, "Each account needs its own pass:", anchor="start")
d.text(330, 230, "3 × D hashes for these 3 accounts.", anchor="start")
d.save(__file__)
