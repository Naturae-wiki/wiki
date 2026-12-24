"""Message sequence of a first lookup of lab.physics.uni.example, derived from the delegations of the example.
Page computer-networks/internet-protocols/domain-name-system."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, RED, BLUE, GREY

d = Diagram(760, 400)
servers = ["root", "example", "uni.example", "physics.\nuni.example"]
X = [50, 180] + [330 + 122 * i for i in range(4)]
for x, s, c in zip(X, ["client", "resolver"] + servers, ["green", "ochre"] + ["blue"] * 4):
    d.box(x - 48, 14, 96, 42, s, fill=PALE[c], r=6, size=13)
    d.line([(x, 56), (x, 385)], color=GREY, dash="4 4")
y = 80


def msg(a, b, s, color, dash=None):
    global y
    d.line([(a, y), (b, y)], color=color, lw=2, arrow=True, dash=dash)
    lo, hi = min(a, b), max(a, b)
    first = lo == X[0]
    d.text((lo + (X[1] if first else X[2])) / 2, y - 10, s, size=13, color=color)
    y += 32


msg(X[0], X[1], "1  address?", RED)
n = 2
for i, name in enumerate(servers):
    msg(X[1], X[2 + i], f"{n}  address of lab…?", RED)
    last = i == len(servers) - 1
    msg(X[2 + i], X[1], f"{n + 1}  " + ("192.0.2.80" if last else "ask " + ["example", "uni.example", "physics…"][i]), BLUE, "7 4")
    n += 2
msg(X[1], X[0], f"{n}  192.0.2.80", BLUE, "7 4")
d.save(__file__)
