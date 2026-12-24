"""Trellis of the (7,5) convolutional code for the received word 11 00 00 00 01 11: survivors, their
distances and the decoded path. Used by information-theory/channel-coding/convolutional-codes-and-the-viterbi-algorithm."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, GREY, RED, PALE

R = ["11", "00", "00", "00", "01", "11"]
S = ["00", "10", "01", "11"]
d = Diagram(720, 380)
X = lambda t: 100 + 100 * t
Y = lambda s: 90 + 70 * S.index(s)
best, back = {"00": 0}, []
for t, r in enumerate(R):
    new, frm = {}, {}
    for s, c in best.items():
        a, b = int(s[0]), int(s[1])
        for u in ((0, 1) if t < 4 else (0,)):
            out = f"{u ^ a ^ b}{u ^ b}"
            q, k = f"{u}{a}", c + sum(i != j for i, j in zip(out, r))
            d.edge((X(t), Y(s)), (X(t + 1), Y(q)), r=15, color=GREY, lw=1, dash="3 4")
            if q not in new or k < new[q]:
                new[q], frm[q] = k, (s, out)
    for q, (s, _) in frm.items():
        d.edge((X(t), Y(s)), (X(t + 1), Y(q)), r=15, lw=1.5)
    d.text(X(t) + 50, 34, r, mono=True, size=16)
    back.append((frm, new))
    best = new
q, path = "00", []
for t in range(5, -1, -1):
    s, out = back[t][0][q]
    d.edge((X(t), Y(s)), (X(t + 1), Y(q)), r=15, color=RED, lw=4)
    d.text(X(t) + 50, 340, out, mono=True, size=16, color=RED)
    d.text(X(t) + 50, 362, q[0], mono=True, size=16)
    path.append((t + 1, q))
    q = s
path.append((0, "00"))
for t in range(7):
    for s, c in ({"00": 0} if t == 0 else back[t - 1][1]).items():
        on = (t, s) in path
        d.node(X(t), Y(s), c, r=15, fill=PALE["red"] if on else "#ffffff", lw=2.5 if on else 1.5)
for s in S:
    d.text(40, Y(s), s, mono=True, size=16)
d.text(40, 62, "state", size=13)
for y, w in ((34, "received"), (340, "decoded"), (362, "input bit")):
    d.text(14, y, w, size=13, anchor="start")
d.save(__file__)
