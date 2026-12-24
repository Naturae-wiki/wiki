"""1234 x 5678 as four partial products, and the three that Karatsuba computes (page: fast-multiplication)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

m = 100
(a, b), (c, e) = divmod(1234, m), divmod(5678, m)
P, Q, R = a * c, b * e, (a + b) * (c + e)
d = Diagram(720, 330)
d.text(170, 20, "four partial products", size=15, bold=True)
X, Y, W, H = 80, 70, 110, 90
for i, (n, v) in enumerate((("c", c), ("d", e))):
    d.text(X + W * (i + .5), Y - 18, f"{n} = {v}", size=14)
for j, (n, v) in enumerate((("a", a), ("b", b))):
    d.text(X - 10, Y + H * (j + .5), f"{n} = {v}", size=14, anchor="end")
cells = [[("ac", P, "blue"), ("ad", a * e, "grey")], [("bc", b * c, "grey"), ("bd", Q, "ochre")]]
for j, row in enumerate(cells):
    for i, (n, v, col) in enumerate(row):
        d.box(X + W * i, Y + H * j, W, H, f"{n}\n{v}", fill=PALE[col], size=16)
d.text(X + W, Y + 2 * H + 24, f"total = (a + b)(c + d) = {a+b} × {c+e} = {R}", size=14)
x = 365
d.text(x + 165, 20, "three products are computed", size=15, bold=True)
for k, (s, col) in enumerate(((f"P = ac = {P}", "blue"), (f"Q = bd = {Q}", "ochre"), (f"R = (a + b)(c + d) = {R}", "green"))):
    d.box(x, 45 + 40 * k, 330, 32, s, fill=PALE[col], size=14)
d.text(x + 165, 184, f"ad + bc = R − P − Q = {R - P - Q}", size=14)
for k, (s, t) in enumerate(((f"{P*m*m}", "P · 10000"), (f"{(R-P-Q)*m}", "(R − P − Q) · 100"), (f"{Q}", "Q"))):
    d.text(x + 130, 215 + 22 * k, s, size=15, anchor="end", mono=True)
    d.text(x + 150, 215 + 22 * k, t, size=13, anchor="start")
d.line([(x + 50, 274), (x + 135, 274)])
d.text(x + 130, 290, f"{P*m*m + (R-P-Q)*m + Q}", size=15, anchor="end", mono=True, bold=True)
d.text(x + 150, 290, "= 1234 × 5678", size=13, anchor="start")
d.save(__file__)
