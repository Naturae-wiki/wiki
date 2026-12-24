"""Left: enthalpy terms for removing a proton from gaseous HF, HCl, HBr and HI, relative to HI (bond energies from
Chemistry 2e, electron affinities from the mendeleev data package). Right: measured pKa at 25 C of oxoacids against
the number of oxygen atoms without hydrogen on the central atom, with the rule 8 - 5n.
Used by content/general-chemistry/equilibrium-acids-and-bases/acid-strength-and-molecular-structure.md"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

BOND = [569, 432, 370, 295]          # kJ/mol
AFFINITY = [328.2, 348.6, 324.5, 295.2]
fig = Svg(660, 330, font=13)
X = lambda i: 95 + 60 * i
Y = lambda e: 225 - e * 0.62
fig.text(180, 20, "Hydrogen halides, relative to HI", weight="bold")
fig.line(65, 45, 65, 280)
fig.line(65, Y(0), 300, Y(0), width=0.8, dash="2 3")
for e in (-50, 0, 50, 100, 150, 200, 250):
    fig.line(60, Y(e), 65, Y(e))
    fig.text(55, Y(e) + 4.5, str(e).replace("-", "−"), anchor="end")
for i, s in enumerate(("HF", "HCl", "HBr", "HI")):
    fig.text(X(i), 300, s)
fig.raw('<text x="16" y="162" font-size="13" text-anchor="middle" fill="#2b2724" transform="rotate(-90 16 162)">energy / (kJ/mol)</text>')
bond = [d - BOND[3] for d in BOND]
ea = [AFFINITY[3] - a for a in AFFINITY]
total = [b + a for b, a in zip(bond, ea)]
for ys, c, dash in ((bond, BLUE, None), (ea, GREEN, "2 4"), (total, RED, "7 4")):
    fig.path([(X(i), Y(v)) for i, v in enumerate(ys)], c, 2, dash)
    for i, v in enumerate(ys):
        fig.circle(X(i), Y(v), 3, fill=c, stroke=c)
fig.text(145, 82, "breaking the H–X bond", color=BLUE, anchor="start")
fig.text(103, 190, "total", color=RED, anchor="end")
fig.text(100, 272, "electron gained by X", color=GREEN, anchor="start")

P = lambda n: 455 + 72 * n
Q = lambda k: 270 - k * 22
fig.text(520, 20, "Oxoacids in water, 25 °C", weight="bold")
fig.line(385, 45, 385, 280)
fig.line(385, 280, 640, 280)
for k in range(0, 11, 2):
    fig.line(380, Q(k), 385, Q(k))
    fig.text(375, Q(k) + 4.5, str(k), anchor="end")
for n in range(3):
    fig.line(P(n), 280, P(n), 285)
    fig.text(P(n), 300, str(n))
fig.text(512, 320, "oxygen atoms without H, n")
fig.raw('<text x="348" y="162" font-size="13" text-anchor="middle" fill="#2b2724" transform="rotate(-90 348 162)">pK<tspan font-size="9.5" dy="3">a</tspan></text>')
fig.path([(P(n), Q(8 - 5 * n)) for n in (0, 1.6)], INK, 1.4, dash="5 4")
fig.text(502, 135, "rule: 8 − 5n", anchor="start")
DATA = [(0, 5.1e-10, "As(OH)_3", 0), (0, 2.8e-9, "HOBr", 0), (0, 2.9e-8, "HOCl", 0),
        (1, 4.6e-4, "HNO_2", 0), (1, 5.5e-3, "H_3AsO_4", -8), (1, 7.5e-3, "H_3PO_4", 6), (1, 1.6e-2, "H_2SO_3", 16)]
for n, ka, name, dy in DATA:
    fig.circle(P(n), Q(-log10(ka)), 4, fill=RED, stroke=INK, width=0.8)
    left = name != "HNO_2"
    fig.text(P(n) + (-10 if left else 10), Q(-log10(ka)) + 4 + dy, name, anchor="end" if left else "start")
fig.text(P(2) + 8, 232, "HNO_3, H_2SO_4:", anchor="middle")
fig.text(P(2) + 8, 250, "strong", anchor="middle")
fig.save(__file__)
if __name__ == "__main__":
    print(bond, ea, total, file=sys.stderr)
