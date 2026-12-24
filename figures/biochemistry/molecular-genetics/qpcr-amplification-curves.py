"""Amplification curves from the logistic model for three starting numbers of copies, linear and logarithmic.

Each cycle multiplies the copies by 1 + E(1 - N/K), with E = 0.90 and plateau K = 1e12.
Used by content/biochemistry/molecular-genetics/polymerase-chain-reaction.md
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

E, K, NT = 0.90, 1e12, 1e10
runs = [(1e6, "10^6", BLUE, None), (1e4, "10^4", GREEN, "9 4"), (1e2, "10^2", RED, "3 4")]
fig = Svg(660, 350)
W, H, Y0 = 250, 230, 285


def curve(n0):
    out = [n0]
    for _ in range(45):
        out.append(out[-1] * (1 + E * (1 - out[-1] / K)))
    return out


for x0, title, fy, ticks in (
        (65, "Linear scale", lambda n: n / 1.1e12, [(0, "0"), (5e11, "0.5"), (1e12, "1.0")]),
        (385, "Logarithmic scale", lambda n: (log10(n) - 1) / 12, [(10 ** k, "10^{%d}" % k) for k in (2, 4, 6, 8, 10, 12)])):
    fig.line(x0, Y0, x0 + W, Y0)
    fig.line(x0, Y0, x0, Y0 - H)
    for c in (0, 10, 20, 30, 40):
        x = x0 + W * c / 45
        fig.line(x, Y0, x, Y0 + 5)
        fig.text(x, Y0 + 20, str(c), size=13)
    for v, lab in ticks:
        y = Y0 - H * fy(v)
        fig.line(x0 - 5, y, x0, y)
        fig.text(x0 - 9, y + 5, lab, size=13, anchor="end")
    fig.text(x0 + W / 2, Y0 + 42, "Cycle n", size=14)
    fig.text(x0 + W / 2, 24, title, size=15, weight="bold")
    yt = Y0 - H * fy(NT)
    if x0 > 300:
        fig.line(x0, yt, x0 + W, yt, OCHRE, 1.5, "2 5")
        fig.text(x0 + W, yt + 17, "threshold", size=13, color=OCHRE, anchor="end")
    for i, (n0, lab, col, dash) in enumerate(runs):
        ns = curve(n0)
        fig.path([(x0 + W * k / 45, Y0 - H * fy(v)) for k, v in enumerate(ns)], col, 2.2, dash)
        if x0 < 300:  # on the right the curves start at their labelled ticks
            k = next(j for j, v in enumerate(ns) if v > 0.5 * K)
            fig.text(x0 + W * k / 45 - 18, Y0 - H * (0.62 - 0.16 * i), lab, size=13, color=col, anchor="end")
fig.text(65, 46, "N / 10^{12}", size=13, anchor="middle")
fig.text(385, 46, "N", size=13)
fig.save(__file__)
