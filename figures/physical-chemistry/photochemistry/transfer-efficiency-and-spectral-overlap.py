"""Left: efficiency of resonance energy transfer, 1/(1 + (r/R0)^6), against r/R0. Right: model spectra
(Gaussians) of donor emission and acceptor absorption, with the shaded region where they overlap.

Used by content/physical-chemistry/photochemistry/resonance-energy-transfer.md
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 330)
Y0, H = 270, 220

# left
X, W = 62, 250


def p(x, e):
    return X + W * x / 2, Y0 - H * e


fig.text(X + W / 2, 22, "Efficiency against distance", 15, weight="bold")
fig.rect(*p(0.7, 1), W * 0.35, H, fill="#efe6d2", stroke="none")
fig.line(X, Y0, X + W, Y0)
fig.line(X, Y0, X, Y0 - H)
for i in range(5):
    fig.line(p(i / 2, 0)[0], Y0, p(i / 2, 0)[0], Y0 + 5)
    fig.text(p(i / 2, 0)[0], Y0 + 20, f"{i / 2:g}", 13)
for i in range(5):
    fig.line(X - 5, p(0, i / 4)[1], X, p(0, i / 4)[1])
    fig.text(X - 8, p(0, i / 4)[1] + 5, f"{i / 4:g}", 13, anchor="end")
fig.path([p(i / 40, 1 / (1 + (i / 40) ** 6)) for i in range(81)], BLUE, 2.6)
fig.line(*p(0, 0.5), *p(1, 0.5), RED, 1.3, "5 4")
fig.line(*p(1, 0.5), *p(1, 0), RED, 1.3, "5 4")
fig.circle(*p(1, 0.5), 4, fill=RED, stroke=RED)
fig.text(p(1, 0)[0] + 10, p(0, 0.52)[1], "r = R_0", 14, RED, "start")
fig.text(*p(0.32, 0.86), "transfer", 14, INK)
fig.text(*p(1.71, 0.17), "no transfer", 14, INK)
fig.text(X + W / 2, Y0 + 42, "distance r/R_0", 13)
fig.raw(f'<text transform="translate({X - 44} {Y0 - H / 2}) rotate(-90)" font-size="13" text-anchor="middle" '
        f'fill="{INK}">transfer efficiency E</text>')

# right
X2, W2, lo, hi = 390, 250, 420, 600


def q(l, y):
    return X2 + W2 * (l - lo) / (hi - lo), Y0 - 0.82 * H * y


def don(l):
    return exp(-((l - 485) / 24) ** 2)


def acc(l):
    return exp(-((l - 520) / 24) ** 2)


L = [lo + 2 * i for i in range(91)]
fig.text(X2 + W2 / 2, 22, "Condition: spectral overlap", 15, weight="bold")
fig.path([q(lo, 0)] + [q(l, min(don(l), acc(l))) for l in L] + [q(hi, 0)], "none", 0, fill="#e3cfa0", close=True)
fig.path([q(l, don(l)) for l in L], GREEN, 2.4)
fig.path([q(l, acc(l)) for l in L], RED, 2.4, "8 4")
fig.line(X2, Y0, X2 + W2, Y0)
for l in range(420, 601, 60):
    fig.line(q(l, 0)[0], Y0, q(l, 0)[0], Y0 + 5)
    fig.text(q(l, 0)[0], Y0 + 20, str(l), 13)
fig.text(X2 + W2 / 2, Y0 + 42, "wavelength / nm", 13)
fig.text(q(478, 0)[0], 58, "donor", 14, GREEN, "end")
fig.text(q(478, 0)[0], 74, "emission", 14, GREEN, "end")
fig.text(q(527, 0)[0], 58, "acceptor", 14, RED, "start")
fig.text(q(527, 0)[0], 74, "absorption", 14, RED, "start")
fig.text(*q(564, 0.5), "overlap", 14, INK, "start")
fig.line(q(562, 0)[0], q(0, 0.48)[1], *q(505, 0.2), INK, 1.1)
fig.circle(*q(505, 0.2), 2.5, fill=INK)
fig.save(__file__)
