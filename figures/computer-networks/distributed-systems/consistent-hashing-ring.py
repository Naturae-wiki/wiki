"""Consistent hashing on a ring of 100 positions before and after a fourth server joins; the owner
of each key is computed. Used by computer-networks/distributed-systems/consistent-hashing."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY

KEYS = [5, 20, 33, 45, 50, 78, 90, 97]
OLD = {"A": 12, "B": 37, "C": 81}
NEW = {**OLD, "D": 62}
COL = {"A": BLUE, "B": GREEN, "C": OCHRE, "D": RED}
R = 105


def owner(key, servers):
    return min(servers, key=lambda s: (servers[s] - key) % 100)


def at(cx, cy, pos, r):
    a = 2 * math.pi * pos / 100
    return cx + r * math.sin(a), cy - r * math.cos(a)


d = Diagram(760, 400)
for cx, servers, title in ((190, OLD, "three servers"), (570, NEW, "after D joins at 62")):
    cy = 200
    d.text(cx, 18, title, size=15, bold=True)
    order = sorted(servers, key=servers.get)
    for i, s in enumerate(order):
        start, end = servers[order[i - 1]], servers[s]
        span = (end - start) % 100
        d.line([at(cx, cy, start + span * t / 40, R) for t in range(41)], color=COL[s], lw=7)
        x, y = at(cx, cy, start + span / 2, 58)
        d.text(x, y, f"{s} owns", size=12, color=COL[s])
        d.text(x, y + 15, f"{(start + 1) % 100} to {end}", size=12, color=COL[s])
    for s in order:
        d.node(*at(cx, cy, servers[s], R), s, r=15, stroke=COL[s], lw=2.5, bold=True, color=COL[s])
        d.text(*at(cx, cy, servers[s], R + 30), servers[s], size=13, bold=True, color=COL[s])
    for k in KEYS:
        x, y = at(cx, cy, k, R)
        s = owner(k, servers)
        if s != owner(k, OLD):
            d.box(x - 7, y - 7, 14, 14, fill=RED, stroke="#ffffff")
        else:
            d.node(x, y, r=6, fill="#ffffff", stroke=INK)
        d.text(*at(cx, cy, k, R + 24), k, size=13)
d.node(180, 382, r=6, stroke=INK)
d.text(194, 382, "key that keeps its server", size=13, anchor="start")
d.box(413, 375, 14, 14, fill=RED, stroke="#ffffff")
d.text(434, 382, "key that moves", size=13, anchor="start")
d.save(__file__)
