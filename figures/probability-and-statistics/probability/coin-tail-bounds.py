"""Exact upper tail of Binomial(100, 1/2) and its Markov, Chebyshev, Hoeffding and Chernoff bounds.
Used by probability-and-statistics/probability/concentration-inequalities."""
import sys
from math import comb, exp, log, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE

d = Diagram(680, 400)
K0, K1, L = 55, 80, 10
f = d.axes(80, 345, 440, 305, [((k - K0) / (K1 - K0), k) for k in range(55, 81, 5)],
           [(1 - e / L, "1" if e == 0 else "10" + "".join("⁻⁰¹²³⁴⁵⁶⁷⁸⁹"["-0123456789".index(c)] for c in f"-{e}")) for e in range(0, 11, 2)],
           "k (heads out of 100)", "")
d.text(80, 18, "bound on P(S ≥ k)", size=13, anchor="start")
def kl(k):
    q = k / 100
    return exp(-100 * (q * log(2 * q) + (1 - q) * log(2 * (1 - q))))
rows = [("Markov", lambda k: 50 / k, OCHRE, "8 4", 0), ("Chebyshev / 2", lambda k: 12.5 / (k - 50) ** 2, GREEN, "3 3", 0),
        ("Hoeffding", lambda k: exp(-2 * (k - 50) ** 2 / 100), BLUE, "10 3 2 3", -8),
        ("Chernoff", kl, RED, None, 4), ("exact", lambda k: sum(comb(100, j) for j in range(k, 101)) / 2 ** 100, INK, None, 8)]
for name, g, c, dash, dy in rows:
    pts = [f((k - K0) / (K1 - K0), 1 + log10(g(k)) / L) for k in range(K0, K1 + 1)]
    d.line(pts, color=c, lw=2, dash=dash)
    if name == "exact":
        for p in pts: d.node(*p, r=2.5, fill=INK)
    d.text(pts[-1][0] + 12, pts[-1][1] + dy, name, color=c, anchor="start", size=13)
d.save(__file__)
