"""Cycles of x -> 2x modulo 15, computed; residues coprime to 15 are white, the others shaded.
Used by discrete-mathematics/number-theory/fermat-and-euler-theorems."""
import sys
from math import cos, gcd, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

N, A = 15, 2
seen, cycles = set(), []
for x in list(range(1, N)) + [0]:
    if x not in seen:
        c = [x]
        while c[-1] * A % N != x:
            c.append(c[-1] * A % N)
        seen |= set(c)
        cycles.append(c)
cop = [c for c in cycles if gcd(c[0], N) == 1]
rest = [c for c in cycles if gcd(c[0], N) != 1]

d = Diagram(800, 250)
d.text(20, 20, "Coprime to 15: two cycles of length 4", anchor="start", bold=True)
d.text(420, 20, "Not coprime to 15", anchor="start", bold=True)
place = {1: (100, 135), 7: (290, 135), 3: (490, 135), 5: (650, 135), 0: (745, 135)}
R = 62
for c in cop + rest:
    x0, y0 = place[c[0]]
    fill = "#ffffff" if gcd(c[0], N) == 1 else PALE["ochre"]
    k = len(c)
    if k == 1:
        d.node(x0, y0, c[0], fill=fill)
        d.loop(x0, y0)
        continue
    rad = R if k > 2 else 45
    P = [(x0 + rad * sin(2 * pi * i / k), y0 - rad * cos(2 * pi * i / k)) for i in range(k)]
    for i, v in enumerate(c):
        d.node(*P[i], v, fill=fill)
        d.edge(P[i], P[(i + 1) % k], arrow=True, bend=10 if k > 2 else 12)
d.text(400, 235, "An arrow goes from x to 2x mod 15.")
d.save(__file__)
