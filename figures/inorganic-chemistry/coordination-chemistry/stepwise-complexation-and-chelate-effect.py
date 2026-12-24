"""Left: fractions of Ni2+ present as [Ni(NH3)n(H2O)6-n]2+ against free ammonia, from the stepwise constants
log K = 2.72, 2.17, 1.66, 1.12, 0.67, -0.03 (25 C). Right: log of the first constant of cobalt(II), nickel(II),
copper(II) and zinc(II) with ammonia, ethylenediamine and edta4-.
Used by content/inorganic-chemistry/coordination-chemistry/stability-of-complexes.md"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

LOGK = [2.72, 2.17, 1.66, 1.12, 0.67, -0.03]
BETA = [0.0]
for k in LOGK:
    BETA.append(BETA[-1] + k)


def fractions(p):
    t = [10 ** (b + n * p) for n, b in enumerate(BETA)]
    return [v / sum(t) for v in t]


fig = Svg(660, 380)
X = lambda p: 62 + (p + 5) * 306 / 6
Y = lambda f: 315 - 250 * f
fig.line(X(-5), Y(0), X(1), Y(0))
fig.line(X(-5), Y(0), X(-5), Y(1))
for e in range(-5, 2):
    fig.line(X(e), Y(0), X(e), Y(0) + 5)
    fig.text(X(e), Y(0) + 22, str(e).replace("-", "−"), 13)
for f in (0, 0.5, 1):
    fig.line(X(-5) - 5, Y(f), X(-5), Y(f))
    fig.text(X(-5) - 9, Y(f) + 5, f"{f:g}", 13, anchor="end")
fig.text(X(-2), 362, "log of free ammonia, [NH_3]", 14)
fig.text(X(-5), 24, "Fraction of nickel with n ammonia", 14, anchor="start", weight="bold")
col = [INK, BLUE, RED, GREEN, OCHRE, BLUE, INK]
dash = [None, None, "7 4", None, "7 4", "3 3", None]
grid = [-5 + i * 6 / 120 for i in range(121)]
for n in range(7):
    v = [(p, fractions(p)[n]) for p in grid]
    fig.path([(X(p), Y(f)) for p, f in v if f > 0.002], col[n], 2, dash[n])
    p, f = max(v, key=lambda q: q[1])
    if n == 0:
        p, f = -4.6, 0.99
    if n == 6:
        p, f = 0.5, fractions(0.55)[6]
    fig.text(X(p), Y(f) - 8, str(n), 14, col[n], weight="bold")
M = ["Co", "Ni", "Cu", "Zn"]
D = [("edta^{4−}", RED, [16.31, 18.62, 18.80, 16.50]), ("en", GREEN, [None, 7.38, 10.48, 5.66]), ("NH_3", BLUE, [1.99, 2.72, 4.04, 2.21])]
U = lambda i: 450 + 50 * i
V = lambda k: 315 - 12.5 * k
fig.line(425, V(0), 610, V(0))
fig.line(425, V(0), 425, V(20))
for k in range(0, 21, 5):
    fig.line(420, V(k), 425, V(k))
    fig.text(416, V(k) + 5, str(k), 13, anchor="end")
for i, m in enumerate(M):
    fig.text(U(i), 337, m, 14)
fig.text(518, 362, "metal ion, charge 2+", 14)
fig.text(425, 24, "First constant, log K_1", 14, anchor="start", weight="bold")
for s, c, v in D:
    q = [(U(i), V(k)) for i, k in enumerate(v) if k is not None]
    fig.path(q, c, 2)
    for x, y in q:
        fig.circle(x, y, 4, c, c)
    fig.text(q[-1][0] + 9, q[-1][1] + 5, s, 14, c, "start")
fig.save(__file__)
