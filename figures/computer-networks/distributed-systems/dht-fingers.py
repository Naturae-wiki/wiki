"""Finger table of peer 3 and the lookup of key 50 on a ring of 64 positions; fingers and path are computed.
Used by computer-networks/distributed-systems/peer-to-peer-networks-and-distributed-hash-tables."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, GREY, PALE

M, SIZE, START, KEY = 6, 64, 3, 50
PEERS = [3, 9, 17, 22, 30, 37, 45, 52, 58, 61]


def succ(x):
    return min(PEERS, key=lambda p: (p - x) % SIZE)


def fingers(n):
    return [succ(n + 2 ** i) for i in range(M)]


path = [START]
while (KEY - path[-1]) % SIZE > (succ(path[-1] + 1) - path[-1]) % SIZE:
    n = path[-1]
    path.append(max((f for f in fingers(n) if 0 < (f - n) % SIZE < (KEY - n) % SIZE), key=lambda f: (f - n) % SIZE))
owner = succ(KEY)
print(path, owner, sorted(set(fingers(START))))

d = Diagram(740, 420)
CX, CY, R = 220, 210, 155


def at(pos, r=R):
    a = 2 * math.pi * pos / SIZE
    return CX + r * math.sin(a), CY - r * math.cos(a)


d.line([at(i / 2) for i in range(2 * SIZE + 1)], color=GREY)
for f in sorted(set(fingers(START)) - set(path)):
    d.edge(at(START), at(f), r=16, color=BLUE, dash="5 4", arrow=True)
for a, b in zip(path, path[1:]):
    d.edge(at(a), at(b), r=16, color=RED, lw=3, arrow=True)
for p in PEERS:
    d.node(*at(p), p, r=16, bold=p in path, stroke=RED if p in path else INK,
           fill=PALE["green"] if p == owner else "#ffffff", lw=2.5 if p in path or p == owner else 1.5)
kx, ky = at(KEY)
d.box(kx - 6, ky - 6, 12, 12, fill=INK)
d.text(*at(KEY, R + 32), "key 50", size=13)
d.text(CX, 16, "0", size=12, color=GREY)
d.line([(CX, 24), (CX, 54)], color=GREY)
x = 440
d.text(x, 90, "Fingers of peer 3", bold=True, anchor="start")
for i, f in enumerate(fingers(START)):
    d.text(x, 116 + 22 * i, f"3 + {2 ** i:>2} = {START + 2 ** i:>2}  →  peer {f}", mono=True, anchor="start")
d.line([(x, 272), (x + 40, 272)], color=BLUE, dash="5 4", arrow=True)
d.text(x + 52, 272, "finger of peer 3, not used", size=13, anchor="start")
d.line([(x, 298), (x + 40, 298)], color=RED, lw=3, arrow=True)
d.text(x + 52, 298, "step of the lookup", size=13, anchor="start")
d.node(x + 20, 326, r=10, fill=PALE["green"], lw=2.5)
d.text(x + 52, 326, "owner of the key", size=13, anchor="start")
d.save(__file__)
