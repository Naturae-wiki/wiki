"""Oxygen saturation of haemoglobin in the concerted (MWC) model with four sites, K_R = 0.15 kPa,
c = K_R/K_T = 0.009 and L = 2.5e5, with the hyperbolas of the pure R and T states and the
hyperbola that has the same half-saturation pressure.

Used by content/biochemistry/enzymes/cooperativity-and-allosteric-regulation.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

KR, C, L = 0.15, 0.009, 2.5e5


def mwc(p):
    a = p / KR
    return (a * (1 + a) ** 3 + L * C * a * (1 + C * a) ** 3) / ((1 + a) ** 4 + L * (1 + C * a) ** 4)


lo, hi = 0.1, 20
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if mwc(mid) < 0.5 else (lo, mid)
P50 = lo

fig = Svg(660, 390)
X, Y, W, H, PM = 80, 325, 540, 280, 16


def q(p, y):
    return X + W * p / PM, Y - H * y


def curve(f, color, width, dash=None):
    fig.path([q(PM * (n / 80) ** 1.6, f(PM * (n / 80) ** 1.6)) for n in range(81)], color, width, dash)


for p, name in ((5, "resting tissue"), (13, "lungs")):
    fig.line(*q(p, 0), *q(p, 1.04), "#a79f90", 1.2, "2 4")
    fig.text(q(p, 0)[0], Y - H * 1.04 - 7, name, 13)
fig.line(X, Y, X + W, Y)
fig.line(X, Y, X, Y - H)
for p in range(0, 17, 2):
    fig.line(q(p, 0)[0], Y, q(p, 0)[0], Y + 5)
    fig.text(q(p, 0)[0], Y + 21, str(p), 13)
for k in range(0, 6):
    y = q(0, k / 5)[1]
    fig.line(X - 5, y, X, y)
    fig.text(X - 9, y + 5, f"{k / 5:.1f}", 13, anchor="end")
curve(lambda p: p / (p + KR), GREEN, 2, "10 4")
curve(lambda p: p / (p + KR / C), OCHRE, 2, "3 4")
curve(lambda p: p / (p + P50), BLUE, 2, "7 4")
curve(mwc, RED, 3)
fig.circle(*q(P50, 0.5), 4.5, fill=INK)
fig.text(q(P50, 0)[0] + 10, q(0, 0.47)[1], "P_{50}", 14, INK, "start")
fig.text(*q(1.5, 0.84), "R only", 14, GREEN, "start")
fig.text(*q(9.3, 0.26), "T only", 14, OCHRE)
fig.text(*q(9.6, 0.62), "one site, same P_{50}", 14, BLUE)
fig.text(*q(8.1, 0.83), "haemoglobin (R and T)", 14, RED, "start")
fig.text(X + W / 2, Y + 47, "partial pressure of oxygen / kPa", 13)
fig.raw(f'<text transform="translate(28 {Y - H / 2}) rotate(-90)" font-size="13" text-anchor="middle" '
        f'fill="{INK}">fraction of sites occupied, Y</text>')
fig.save(__file__)
