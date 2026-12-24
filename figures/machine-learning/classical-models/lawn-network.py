"""Rain/sprinkler/wet lawn/slippery path network with its tables, and the probability of rain
under growing evidence. Used by machine-learning/classical-models/bayesian-networks."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

pR, pS = .2, .3
W = {(0, 0): 0, (0, 1): .9, (1, 0): .8, (1, 1): .98}
J = {(r, s): (pR if r else 1 - pR) * (pS if s else 1 - pS) * W[r, s] for r, s in W}
rain = [pR, (J[1, 0] + J[1, 1]) / sum(J.values()), J[1, 1] / (J[1, 1] + J[0, 1])]

d = Diagram(740, 350)
R, S, Wt, L = (90, 80), (250, 80), (170, 185), (170, 295)
for a, b in ((R, Wt), (S, Wt), (Wt, L)):
    d.edge(a, b, r=33, arrow=True, lw=2)
for p, s in ((R, "rain"), (S, "sprinkler"), (Wt, "wet"), (L, "slippery")):
    d.node(*p, s, r=33, fill=PALE["blue"], size=13)
d.text(90, 28, f"P(R) = {pR}", size=13)
d.text(250, 28, f"P(S) = {pS}", size=13)
d.text(290, 140, "R    S    P(W)", size=13, mono=True, anchor="start", bold=True)
for i, (r, s) in enumerate(W):
    d.text(290, 160 + 18 * i, f"{'yes' if r else 'no':<5}{'yes' if s else 'no':<5}{W[r, s]:.2f}", size=13, mono=True, anchor="start")
d.text(290, 268, "W    P(L)", size=13, mono=True, anchor="start", bold=True)
d.text(290, 288, "no   0.10", size=13, mono=True, anchor="start")
d.text(290, 306, "yes  0.70", size=13, mono=True, anchor="start")
d.text(590, 60, "probability of rain", bold=True)
for i, (v, s) in enumerate(zip(rain, ("before any evidence", "lawn wet", "lawn wet, sprinkler ran"))):
    y = 95 + 75 * i
    d.text(470, y, s, size=13, anchor="start")
    d.box(470, y + 14, 220, 22, fill="#ffffff")
    d.box(470, y + 14, 220 * v, 22, fill=PALE["ochre"])
    d.text(480 + 220 * v, y + 25, f"{v:.2f}", size=13, anchor="start")
d.save(__file__)
