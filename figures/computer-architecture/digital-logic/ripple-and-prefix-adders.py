"""Carries of 1011 + 0110 in a ripple-carry adder with the time each is ready, and the worst delay
of ripple-carry and prefix adders against word length, by following unit-delay gates.
Used by adders-and-arithmetic-circuits."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

N, A, B = 4, 0b1011, 0b0110
g = lambda op, x, y: (op(x[0], y[0]), 1 + max(x[1], y[1]))
AND, OR, XOR = (lambda x, y: x & y), (lambda x, y: x | y), (lambda x, y: x ^ y)


def ripple(a, b):
    c, s, cs = (0, 0), [], [(0, 0)]
    for x, y in zip(a, b):
        p = g(XOR, x, y)
        s.append(g(XOR, p, c))
        c = g(OR, g(AND, x, y), g(AND, p, c))
        cs.append(c)
    return s, cs


def prefix_delay(n):
    G, P, k = [(0, 1)] * n, [(0, 1)] * n, 1
    while k < n:
        for i in range(n - 1, k - 1, -1):
            G[i] = g(OR, G[i], g(AND, P[i], G[i - k]))
            P[i] = g(AND, P[i], P[i - k])
        k *= 2
    return max([G[-1][1]] + [1 + G[i][1] for i in range(n - 1)])


bits = lambda v, n=N: [(v >> i & 1, 0) for i in range(n)]
s, cs = ripple(bits(A), bits(B))
assert sum(v[0] << i for i, v in enumerate(s + [cs[-1]])) == A + B
d = Diagram(760, 560)
S, W, Y = 158, 84, 82
left = lambda i: 88 + (N - 1 - i) * S
for i in range(N):
    x = left(i)
    d.box(x, Y, W, 62, "full\nadder", fill=PALE["blue"], r=4)
    for dx, name, v in ((22, "a", A), (62, "b", B)):
        d.line([(x + dx, Y - 32), (x + dx, Y)], arrow=True)
        d.text(x + dx, Y - 44, f"{name}{'₀₁₂₃'[i]}={v >> i & 1}")
    d.line([(x + W / 2, Y + 62), (x + W / 2, Y + 92)], arrow=True)
    d.text(x + W / 2, Y + 104, f"s{'₀₁₂₃'[i]}={s[i][0]}", bold=True)
for i, (v, t) in enumerate(cs):
    x1 = left(i) + W + S - W if i == 0 else left(i - 1)
    x0 = x1 - (S - W)
    d.line([(x1, Y + 31), (x0, Y + 31)], color=RED, lw=2, arrow=True)
    d.text((x0 + x1) / 2, Y + 15, f"c{'₀₁₂₃₄'[i]}={v}", color=RED, bold=True)
    d.text((x0 + x1) / 2, Y + 49, f"time {t}", size=13)

ns = [4, 8, 16, 24, 32, 48, 64]
r = [max(t for _, t in sum(ripple(bits(0, n), bits(0, n)), [])) for n in ns]
q = [prefix_delay(n) for n in ns]
XM, YM = 64, 140
at = d.axes(75, 500, 560, 220, [(n / XM, n) for n in ns], [(v / YM, v) for v in range(0, YM + 1, 20)],
            "word length in bits", "worst delay in gate delays")
for ys, col, dash, name in ((r, RED, None, "ripple-carry"), (q, BLUE, "6 4", "prefix")):
    pts = [at(n / XM, y / YM) for n, y in zip(ns, ys)]
    d.line(pts, color=col, lw=2, dash=dash)
    for x, y in pts:
        d.node(x, y, r=3.5, fill=col, stroke=col)
    d.text(pts[-1][0] + 12, pts[-1][1], f"{name}: {ys[-1]}", color=col, bold=True, anchor="start", size=13)
d.save(__file__)
