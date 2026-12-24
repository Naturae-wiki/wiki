"""The sequence x -> x^2 + 1 from 2, modulo 97 and 83 (8051 = 83 * 97), for the page integer-factorisation."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import math
from diagram import Diagram, INK, RED, BLUE, PALE

d = Diagram(700, 530)


def rho(p, cx, cy, R, title):
    seq, x = [], 2
    while x not in seq:
        seq.append(x)
        x = (x * x + 1) % p
    mu = seq.index(x)
    lam = len(seq) - mu
    pos = {}
    for k in range(lam):
        a = math.pi / 2 + 2 * math.pi * k / lam
        pos[mu + k] = (cx + R * math.cos(a), cy + R * math.sin(a))
    for k in range(mu):
        pos[k] = (cx, cy + R + 56 * (mu - k))
    for i in range(len(seq)):
        j = i + 1 if i + 1 < len(seq) else mu
        d.edge(pos[i], pos[j], arrow=True, bend=0 if i < mu else 9, color=RED if i >= mu else INK)
    for i, v in enumerate(seq):
        d.node(*pos[i], v, fill=PALE["red"] if i >= mu else "#ffffff")
    d.text(cx, 24, title, bold=True)
    d.text(cx, 44, f"tail {mu}, cycle {lam}", size=13)
    print(p, seq, mu, lam)


rho(97, 170, 180, 75, "modulo 97")
rho(83, 500, 180, 95, "modulo 83")
d.save(__file__)
