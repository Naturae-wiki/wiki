"""The code word of f(x) = 3 + 2x over the integers modulo 7, sent as six values, two of them corrupted.
Used by information-theory/channel-coding/reed-solomon-codes."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

p, n = 7, 6
f = lambda x: (3 + 2 * x) % p
sent = [f(x) for x in range(n)]
got = sent[:]
got[1], got[4] = 1, 0
best = max(((a, b) for a in range(p) for b in range(p)),
           key=lambda ab: sum((ab[0] + ab[1] * x) % p == got[x] for x in range(n)))
assert best == (3, 2)
S, X, Y = 46, 70, 330
at = lambda x, y: (X + S * x, Y - S * y)
d = Diagram(680, 400)
for v in range(p):
    d.line([at(v, 0), at(v, 6)], color=PALE["grey"], lw=1.2)
    d.line([at(0, v), at(6, v)], color=PALE["grey"], lw=1.2)
    d.text(X + S * v, Y + 28, v, size=13)
    d.text(X - 26, Y - S * v, v, size=13)
d.text(X + 3 * S, Y + 52, "point x", size=13)
d.text(X - 26, Y - 6 * S - 30, "value modulo 7", size=13, anchor="start")
for x in range(n):
    if x < 5:                          # pieces of the line, wrapping round modulo 7
        a, b = 3 + 2 * x, 3 + 2 * (x + 1)
        w = 7 * (a // 7)
        if b // 7 == a // 7:
            d.line([at(x, a - w), at(x + 1, b - w)], color=BLUE, lw=1.6, dash="5 4")
    good = got[x] == sent[x]
    if good:
        d.node(*at(x, got[x]), r=8, fill=BLUE, stroke=BLUE)
    else:
        d.node(*at(x, sent[x]), r=8, stroke=BLUE, lw=2)
        cx, cy = at(x, got[x])
        d.box(cx - 8, cy - 8, 16, 16, fill=RED, stroke=RED)
        d.line([at(x, sent[x]), at(x, got[x])], color=RED, lw=1.5)
T, C = 416, 34
d.text(T, 70, "x", anchor="end", italic=True); d.text(T, 108, "sent", anchor="end"); d.text(T, 146, "received", anchor="end")
for x in range(n):
    d.text(T + 14 + C * (x + .5), 70, x, size=13)
    d.box(T + 14 + C * x, 93, C, 30, sent[x])
    d.box(T + 14 + C * x, 131, C, 30, got[x], fill=PALE["red"] if got[x] != sent[x] else "#ffffff", bold=got[x] != sent[x])
L = 400
d.node(L, 210, r=8, fill=BLUE, stroke=BLUE); d.text(L + 20, 210, "received correctly", anchor="start")
d.box(L - 8, 232, 16, 16, fill=RED, stroke=RED); d.text(L + 20, 240, "received, wrong", anchor="start")
d.node(L, 270, r=8, stroke=BLUE, lw=2); d.text(L + 20, 270, "sent, lost", anchor="start")
d.line([(L - 12, 300), (L + 12, 300)], color=BLUE, lw=1.6, dash="5 4")
d.text(L + 20, 300, "steps of 3 + 2x without wrap", anchor="start")
d.save(__file__)
