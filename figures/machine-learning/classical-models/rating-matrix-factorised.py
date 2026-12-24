"""Small rating table and its rank-one factorisation fitted by stochastic gradient descent, with the
same settings as the page's program. Used by machine-learning/classical-models/recommender-systems."""
import random
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, INK, RED

ratings = {"Ann": [5, 4, 1, None], "Bob": [4, 5, 2, 1], "Cleo": [1, 2, 5, 4], "Dan": [2, 1, 4, 5]}
rng = random.Random(1)
known = [(u, i, r) for u in ratings for i, r in enumerate(ratings[u]) if r]
mean = sum(r for *_, r in known) / len(known)
P = {u: rng.gauss(0, .1) for u in ratings}
Q = [rng.gauss(0, .1) for _ in range(4)]
for _ in range(3000):
    rng.shuffle(known)
    for u, i, r in known:
        e, p, q = r - mean - P[u] * Q[i], P[u], Q[i]
        P[u] += .02 * (e * q - .05 * p)
        Q[i] += .02 * (e * p - .05 * q)

d = Diagram(720, 300)
num = lambda v: f"{v:+.1f}".replace("-", "\u2212")
d.text(190, 25, "known ratings", bold=True)
d.text(540, 25, f"mean {mean:.2f} + person factor × film factor", bold=True)
for i in range(4):
    d.text(115 + 50 * i, 88, f"film {i + 1}", size=12)
    d.text(465 + 50 * i, 60, f"film {i + 1}", size=12)
    d.text(465 + 50 * i, 82, num(Q[i]), size=13, color=RED)
for j, u in enumerate(ratings):
    y = 100 + 42 * j
    d.text(75, y + 21, u, anchor="end")
    d.text(382, y + 21, u, anchor="end")
    d.text(428, y + 21, num(P[u]), size=13, color=RED, anchor="end")
    for i, r in enumerate(ratings[u]):
        v = mean + P[u] * Q[i]
        shade = lambda t: PALE["blue"] if t and t > mean else "#ffffff"
        d.box(90 + 50 * i, y, 50, 42, r or "?", fill=shade(r))
        d.box(440 + 50 * i, y, 50, 42, f"{v:.1f}", fill=shade(v))
d.box(240, 100, 50, 42, stroke=INK, lw=4)
d.box(590, 100, 50, 42, stroke=INK, lw=4)
d.text(360, 288, "shaded: above the mean;  heavy box: the missing rating", size=13)
d.save(__file__)
