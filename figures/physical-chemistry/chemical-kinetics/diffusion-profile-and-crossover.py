"""Left: steady concentration of B around one A, relative to the bulk value, 1 - (k/k_D) R/r, for an
instantaneous reaction (k = k_D), for k = k_D/2 and for a slow reaction (k = 0.05 k_D). Right: observed rate
constant k_a k_D/(k_a + k_D) against the activation constant k_a in water (0.89 mPa s) and hexadecane
(3.34 mPa s) at 298.15 K, with k_D = 8RT/3 eta.

Used by content/physical-chemistry/chemical-kinetics/diffusion-controlled-reactions.md
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 335)
Y0, H = 272, 222

# left
X, W = 62, 250


def p(r, c):
    return X + W * r / 8, Y0 - H * c


fig.text(X + W / 2, 22, "B around one A at steady state", 15, weight="bold")
fig.rect(X, Y0 - H, W / 8, H, fill="#efe6d2", stroke="none")
fig.line(X, Y0, X + W, Y0)
fig.line(X, Y0, X, Y0 - H)
for r in range(0, 9, 2):
    fig.line(p(r, 0)[0], Y0, p(r, 0)[0], Y0 + 5)
    fig.text(p(r, 0)[0], Y0 + 20, str(r), 13)
for c in (0, 0.5, 1):
    fig.line(X - 5, p(0, c)[1], X, p(0, c)[1])
    fig.text(X - 8, p(0, c)[1] + 5, f"{c:g}", 13, anchor="end")
fig.line(*p(0, 1), *p(8, 1), INK, 1, "2 4")
for s, c, dash in ((1, RED, None), (0.5, OCHRE, "9 4"), (0.05, BLUE, "2 4")):
    fig.path([p(1 + 7 * i / 70, 1 - s / (1 + 7 * i / 70)) for i in range(71)], c, 2.5, dash)
fig.text(*p(2.2, 0.36), "every contact reacts", 13, RED, "start")
fig.text(*p(1.85, 0.885), "k_a = k_D", 13, OCHRE, "start")
fig.text(*p(1.15, 1.035), "k_a much smaller than k_D", 13, BLUE, "start")
fig.text(*p(0.5, 0.5), "A", 16, INK, weight="bold")
fig.text(X + W / 2, Y0 + 43, "distance r/R", 13)
fig.raw(f'<text transform="translate({X - 38} {Y0 - H / 2}) rotate(-90)" font-size="13" text-anchor="middle" '
        f'fill="{INK}">[B] relative to the bulk</text>')

# right
X2, W2, lo, hi, yl, yh = 412, 232, 6, 13, 6, 11


def q(a, b):
    return X2 + W2 * (a - lo) / (hi - lo), Y0 - H * (b - yl) / (yh - yl)


fig.text(X2 + W2 / 2, 22, "From activation to diffusion control", 15, weight="bold")
fig.line(X2, Y0, X2 + W2, Y0)
fig.line(X2, Y0, X2, Y0 - H)
for a in range(lo, hi + 1):
    fig.line(q(a, yl)[0], Y0, q(a, yl)[0], Y0 + 5)
    fig.text(q(a, yl)[0], Y0 + 20, str(a), 13)
for b in range(yl, yh + 1):
    fig.line(X2 - 5, q(lo, b)[1], X2, q(lo, b)[1])
    fig.text(X2 - 8, q(lo, b)[1] + 5, str(b), 13, anchor="end")
fig.path([q(6, 6), q(11, 11)], INK, 1.2, "3 4")
for eta, c, dash in ((0.89e-3, BLUE, None), (3.34e-3, GREEN, "9 4")):
    kd = 8 * 8.314462618 * 298.15 / (3 * eta) * 1e3
    fig.path([q(lo + 7 * i / 70, log10(1 / (10 ** -(lo + 7 * i / 70) + 1 / kd))) for i in range(71)], c, 2.5, dash)
fig.text(*q(12.95, 10.05), "water", 14, BLUE, "end")
fig.text(*q(12.95, 8.93), "hexadecane", 14, GREEN, "end")
fig.text(*q(9.75, 10.45), "k = k_a", 13, INK, "end")
fig.text(X2 + W2 / 2, Y0 + 43, "log_{10} k_a", 13)
fig.raw(f'<text transform="translate({X2 - 33} {Y0 - H / 2}) rotate(-90)" font-size="13" text-anchor="middle" '
        f'fill="{INK}">log₁₀ k  (k in L mol⁻¹ s⁻¹)</text>')
fig.save(__file__)
