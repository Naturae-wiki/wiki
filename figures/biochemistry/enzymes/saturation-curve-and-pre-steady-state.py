"""Left: Michaelis-Menten rate v/v_max against [S]/K_M with its two limits. Right: fraction of enzyme
present as ES after mixing, for constant [S] = K_M/2, K_M and 4K_M, with k_1 = 1e7 L/(mol s),
k_-1 = 900 1/s, k_cat = 100 1/s.

Used by content/biochemistry/enzymes/michaelis-menten-kinetics.md
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 340)
Y, H = 280, 220


def axes(x, w, xmax, ticks, title, xl, yl):
    fig.text(x + w / 2, 20, title, 15, weight="bold")
    fig.line(x, Y, x + w + 5, Y)
    fig.line(x, Y, x, Y - H - 6)
    for t in ticks:
        fig.line(x + w * t / xmax, Y, x + w * t / xmax, Y + 5)
        fig.text(x + w * t / xmax, Y + 20, str(t), 13)
    for t in (0, 0.5, 1):
        fig.line(x - 5, Y - H * t, x, Y - H * t)
        fig.text(x - 8, Y - H * t + 5, str(t), 13, anchor="end")
    fig.text(x + w / 2, Y + 44, xl, 14)
    fig.raw(f'<text transform="translate({x - 38} {Y - H / 2}) rotate(-90)" font-size="14" text-anchor="middle" '
            f'fill="{INK}">{yl}</text>')


X, W = 52, 255
axes(X, W, 10, range(0, 11, 2), "Rate and substrate", "[S] / K_M", "v / v<tspan font-size=\"10\" dy=\"4\">max</tspan>")


def p(s, v):
    return X + W * s / 10, Y - H * v


fig.line(*p(0, 1), *p(10, 1), RED, 1.6, "7 4")
fig.line(*p(0, 0), *p(1, 1), OCHRE, 1.6, "2 4")
fig.path([p(s / 8, s / 8 / (1 + s / 8)) for s in range(81)], BLUE, 2.6)
fig.line(*p(1, 0), *p(1, 0.5), INK, 1, "4 3")
fig.line(*p(0, 0.5), *p(1, 0.5), INK, 1, "4 3")
fig.circle(*p(1, 0.5), 4, fill=BLUE, stroke=BLUE)
fig.text(*p(1.4, 0.46), "[S] = K_M", 13, BLUE, "start")
fig.text(*p(6.5, 1.03), "v_{max}", 14, RED)
fig.text(*p(1.1, 0.9), "initial slope", 13, OCHRE, "start")

X2, W2 = 385, 205
axes(X2, W2, 4, range(5), "After mixing", "time / ms", "[ES] / [E]<tspan font-size=\"10\" dy=\"4\">T</tspan>")
KM = 1e-4
for r, c, d, name in ((0.5, GREEN, "2 4", "K_M/2"), (1, BLUE, None, "K_M"), (4, RED, "8 4", "4K_M")):
    k = 1e7 * r * KM + 1000
    fig.path([(X2 + W2 * t / 80, Y - H * r / (1 + r) * (1 - exp(-k * t / 20 / 1e3))) for t in range(81)], c, 2.4, d)
    fig.text(X2 + W2 + 8, Y - H * r / (1 + r) + 5, name, 13, c, "start")
fig.text(X2 + W2 + 24, Y - H - 2, "[S] =", 13)
fig.save(__file__)
