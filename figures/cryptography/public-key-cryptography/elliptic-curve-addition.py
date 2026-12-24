"""The curve y² = x³ + 2x + 2: chord construction over the real numbers (left) and the multiples of G = (5, 1) modulo
17 (right), each point labelled with its multiple. All points computed here.
Used by content/cryptography/public-key-cryptography/elliptic-curve-cryptography.md"""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

d = Diagram(780, 400)
f = lambda x: x ** 3 + 2 * x + 2

# left: real curve
cx, cy, u = 130, 205, 52
px = lambda x, y: (cx + 1.6 * u * x, cy - u * y)
lo, hi = -1, 0
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
xs = [hi + (1.62 - hi) * (i / 60) ** 2 for i in range(61)]
d.line([px(x, -math.sqrt(max(f(x), 0))) for x in reversed(xs)] + [px(x, math.sqrt(max(f(x), 0))) for x in xs],
       color=BLUE, lw=2.2)
d.line([px(-1.2, 0), px(1.8, 0)], color=GREY, lw=1)
P, Q = (-0.6, math.sqrt(f(-0.6))), (0.2, math.sqrt(f(0.2)))
lam = (Q[1] - P[1]) / (Q[0] - P[0])
x3 = lam ** 2 - P[0] - Q[0]
y3 = P[1] + lam * (x3 - P[0])
assert abs(y3 ** 2 - f(x3)) < 1e-9
line = lambda x: (x, P[1] + lam * (x - P[0]))
d.line([px(*line(-1.2)), px(*line(1.62))])
d.line([px(x3, y3), px(x3, -y3)], dash="5 4")
for (x, y), s, dx, dy in ((P, "P", -4, -16), (Q, "Q", -4, -16), ((x3, y3), "R", -8, -16), ((x3, -y3), "P + Q", -34, 10)):
    X, Y = px(x, y)
    d.node(X, Y, r=4.5, fill=RED if s == "P + Q" else INK, stroke=RED if s == "P + Q" else INK)
    d.text(X + dx, Y + dy, s, bold=True, color=RED if s == "P + Q" else INK)
d.text(150, 16, "Over the real numbers", bold=True)

# right: modulo 17
p, a = 17, 2


def add(P1, P2):
    if P1 is None:
        return P2
    if P1[0] == P2[0] and (P1[1] + P2[1]) % p == 0:
        return None
    if P1 == P2:
        m = (3 * P1[0] ** 2 + a) * pow(2 * P1[1], -1, p)
    else:
        m = (P2[1] - P1[1]) * pow(P2[0] - P1[0], -1, p)
    x = (m * m - P1[0] - P2[0]) % p
    return x, (m * (P1[0] - x) - P1[1]) % p


d.text(570, 16, "Modulo 17", bold=True)
c, x0, y0 = 20, 410, 366
for i in range(17):
    d.line([(x0 + i * c, y0), (x0 + i * c, y0 - 16 * c)], color=PALE["grey"], lw=1)
    d.line([(x0, y0 - i * c), (x0 + 16 * c, y0 - i * c)], color=PALE["grey"], lw=1)
    if i % 4 == 0:
        d.text(x0 + i * c, y0 + 18, i, size=12)
        d.text(x0 - 16, y0 - i * c, i, size=12)
d.line([(x0, y0 - 8.5 * c), (x0 + 16 * c, y0 - 8.5 * c)], color=GREY, dash="4 4", lw=1)
T, k = (5, 1), 1
while T:
    d.node(x0 + T[0] * c, y0 - T[1] * c, k, r=9.5, size=12, fill=PALE["ochre" if k in (3, 7, 2) else "blue"], lw=1,
           bold=k in (3, 7, 2))
    T, k = add(T, (5, 1)), k + 1
assert k == 19
d.save(__file__)
