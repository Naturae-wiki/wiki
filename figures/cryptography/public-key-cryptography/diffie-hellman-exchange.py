"""Left: the Diffie-Hellman exchange with p = 47, g = 2 and the private numbers 7 and 18. Right: the powers of 2 modulo
47 for the exponents 0 to 22, which show no order. All values computed here.
Used by content/cryptography/public-key-cryptography/diffie-hellman-key-exchange.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, BLUE, PALE

p, g, q, a, b = 47, 2, 23, 7, 18
A, B = pow(g, a, p), pow(g, b, p)
K = pow(B, a, p)
assert K == pow(A, b, p)

d = Diagram(780, 340)
xa, xb = 80, 330
for x, name, s in ((xa, "Alice", f"secret a = {a}"), (xb, "Bob", f"secret b = {b}")):
    d.text(x, 22, name, size=16, bold=True)
    d.box(x - 66, 44, 132, 34, s, fill=PALE["red"])
    d.line([(x, 78), (x, 258)])
d.line([(xa, 130), (xb, 130)], arrow=True)
d.text((xa + xb) / 2, 116, f"A = 2^{a} mod 47 = {A}")
d.line([(xb, 190), (xa, 190)], arrow=True)
d.text((xa + xb) / 2, 176, f"B = 2^{b} mod 47 = {B}")
d.text((xa + xb) / 2, 214, "(everyone sees 47, 2, A, B)", size=12)
d.box(xa - 66, 258, 132, 52, f"{B}^{a} mod 47\n= {K}", fill=PALE["green"])
d.box(xb - 66, 258, 132, 52, f"{A}^{b} mod 47\n= {K}", fill=PALE["green"])

at = d.axes(470, 270, 290, 220, [(x / 23, x) for x in range(0, 23, 5)], [(v / 47, v) for v in range(0, 47, 10)],
            "exponent x", "2^x mod 47")
for x in range(q):
    X, Y = at(x / 23, pow(g, x, p) / 47)
    special = x in (a, b)
    d.node(X, Y, r=6 if special else 3.5, fill=RED if special else BLUE, stroke=RED if special else BLUE)
    if special:
        d.text(X + 11, Y - 8, "A" if x == a else "B", bold=True, color=RED, anchor="start")
d.save(__file__)
