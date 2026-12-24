"""Values of x on a leader and two followers with asynchronous replication; each read's answer is computed.
Used by computer-networks/distributed-systems/replication-and-consistency-models."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

WRITE = 10
LAG = {"L": 0, "F1": 10, "F2": 50}
READS = [("W", "F2", 25), ("R", "F1", 30), ("R", "F2", 45), ("R", "F2", 70)]
NAME = {"L": "leader L", "F1": "follower F1", "F2": "follower F2"}
Y = {"L": 84, "F1": 154, "F2": 224}
X, U = 120, 7.4

d = Diagram(760, 350)
for s, y in Y.items():
    new = WRITE + LAG[s]
    d.text(X - 12, y, NAME[s], bold=True, anchor="end")
    d.box(X, y - 15, new * U, 30, "x = 0", fill="#ffffff")
    d.box(X + new * U, y - 15, (80 - new) * U, 30, fill=PALE["blue"])
    d.text(X + 76 * U, y, "x = 1")
    if LAG[s]:
        d.line([(X + WRITE * U, Y["L"] + 15), (X + new * U, y - 16)], color=BLUE, arrow=True, dash="5 4")
d.text(X + WRITE * U, 26, "W writes 1", size=13)
d.line([(X + WRITE * U, 36), (X + WRITE * U, 67)], arrow=True)
seen = {"W": 1, "R": 0}
for who, s, t in READS:
    v = int(t >= WRITE + LAG[s])
    bad = v < seen[who]
    seen[who] = max(seen[who], v)
    x, y = X + t * U, Y[s]
    if s == "F1":
        d.line([(x, y + 32), (x, y + 16)], arrow=True)
        d.text(x + 8, y + 32, f"{who} reads {v}", size=13, anchor="start")
    else:
        d.line([(x, y + 42), (x, y + 16)], color=RED if bad else INK, arrow=True)
        d.text(x, y + 53, f"{who} reads {v}", size=13, color=RED if bad else INK, bold=bad)
        if bad:
            d.text(x, y + 69, "old value", size=12, color=RED)
d.line([(X, 312), (X + 80 * U, 312)])
for t in range(0, 81, 10):
    d.line([(X + t * U, 312), (X + t * U, 317)])
    d.text(X + t * U, 328, f"{t} ms" if t == 80 else t, size=12)
d.save(__file__)
