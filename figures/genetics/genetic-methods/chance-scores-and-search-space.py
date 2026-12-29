"""Left: best ungapped local scores (+1 match, -1 mismatch) of 5000 pairs of unrelated random DNA
sequences of 200 bases, with the extreme-value formula. Right: expected number of chance hits
E = m n 3^-(S+1) against the score S for two search spaces.
Used by genetics/genetic-methods/sequence-alignment.
"""
import sys
from math import exp, log10
from pathlib import Path
import numpy as np
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

N, L = 5000, 200
E = lambda mn, s: mn * 3.0 ** -(s + 1)
rng = np.random.default_rng(1)
a, b = rng.integers(0, 4, (N, L)), rng.integers(0, 4, (N, L))
H, best = np.zeros((N, L + 1), int), np.zeros(N, int)
for i in range(L):
    new = np.zeros_like(H)
    new[:, 1:] = np.maximum(0, H[:, :-1] + np.where(a[:, i:i + 1] == b, 1, -1))
    H, best = new, np.maximum(best, new.max(axis=1))
if __name__ == "__main__":
    print("mean", best.mean(), "share with S >= 12:", (best >= 12).mean(), "max", best.max())

fig = Svg(660, 340)
X0, Y0, DX, SY, S0 = 62, 270, 23, 570, 5
fig.text(180, 24, "Unrelated sequences, 200 × 200", 15, weight="bold")
for k in range(5):
    y = Y0 - SY * k / 10
    fig.line(X0 - 5, y, X0, y)
    fig.text(X0 - 9, y + 5, f"{10 * k}%", 13, anchor="end")
for s in range(S0, 16):
    x = X0 + DX * (s - S0) + 4
    h = SY * (best == s).mean()
    if h > 0.3:
        fig.rect(x, Y0 - h, DX - 4, h, fill="#c9d6df", stroke=BLUE, width=1.2)
    p = exp(-E(L * L, s + 1)) - exp(-E(L * L, s))
    fig.circle(x + DX / 2 - 2, Y0 - SY * p, 3.5, fill=RED, stroke=RED)
    if s % 2:
        fig.text(x + DX / 2 - 2, Y0 + 18, str(s), 13)
fig.line(X0, Y0, X0 + DX * 11 + 6, Y0)
fig.line(X0, Y0, X0, 38)
fig.text(X0 + 128, Y0 + 40, "best local score S", 14)
fig.rect(196, 52, 14, 12, fill="#c9d6df", stroke=BLUE, width=1.2)
fig.text(216, 63, "5000 pairs", 13, anchor="start")
fig.circle(203, 79, 3.5, fill=RED, stroke=RED)
fig.text(216, 84, "formula", 13, anchor="start")

GX, GY = lambda s: 410 + 7.2 * s, lambda e: 38 + (12 - e) * 232 / 24
fig.text(525, 24, "Chance hits expected", 15, weight="bold")
for e in range(-12, 13, 6):
    fig.line(405, GY(e), 410, GY(e))
    fig.text(401, GY(e) + 5, f"10^{{{str(e).replace('-', '−')}}}" if e else "1", 13, anchor="end")
for s in range(0, 31, 10):
    fig.line(GX(s), Y0, GX(s), Y0 + 5)
    fig.text(GX(s), Y0 + 20, str(s), 13)
fig.line(410, Y0, 640, Y0)
fig.line(410, Y0, 410, 38)
fig.line(410, GY(0), 636, GY(0), width=1, dash="3 4")
fig.line(GX(20), 42, GX(20), Y0, OCHRE, 1.4, "6 4")
for mn, col, dash in ((4e4, BLUE, None), (2e11, RED, "8 4")):
    fig.path([(GX(s), GY(log10(E(mn, s)))) for s in (0, 30)], col, 2.4, dash)
    fig.circle(GX(20), GY(log10(E(mn, 20))), 4.5, fill=col, stroke=col)
fig.text(GX(20) + 9, 96, "200 × 10^9", 13, RED, anchor="start")
fig.text(GX(1), 226, "200 × 200", 13, BLUE, anchor="start")
fig.text(525, Y0 + 40, "score S", 14)
fig.save(__file__)
