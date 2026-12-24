"""Left: the propagation cycle of the hydrogen-bromine chain, with initiation, termination and the
inhibiting step. Right: first and second explosion limits from the criterion phi = 0 for a branching
chain, phi = 2 k_b x c - k_t x c^2 - k_w, i.e. c/c0 = g (1 -+ sqrt(1 - 1/g^2)), g = k_b(T)/k_b(T0),
with T0 = 700 K and an assumed activation energy of 70 kJ/mol for the branching step.

Used by content/physical-chemistry/chemical-kinetics/chain-reactions.md
"""
import sys
from math import exp, log10, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 350)
fig.text(160, 22, "Hydrogen and bromine", 15, weight="bold")
# carriers
for x, t in ((60, "Br•"), (260, "H•")):
    fig.circle(x, 175, 24, fill="#efe7d8", stroke=INK)
    fig.text(x, 180, t, 15, weight="bold")
# upper arc Br -> H, lower arc H -> Br
fig.curved(76, 150, 160, 62, 242, 149, BLUE, 2.2)
fig.curved(244, 200, 160, 288, 78, 201, BLUE, 2.2)
fig.text(76, 98, "+ H_2", 14, BLUE)
fig.text(246, 98, "− HBr", 14, BLUE)
fig.text(248, 262, "+ Br_2", 14, BLUE)
fig.text(104, 262, "− HBr", 14, BLUE)
fig.text(160, 94, "step 2", 13, BLUE)
fig.text(160, 266, "step 3", 13, BLUE)
# inhibition, straight dashed H -> Br
fig.arrow(232, 175, 90, 175, OCHRE, 1.8, "6 4")
fig.text(161, 166, "step 4: + HBr", 13, OCHRE)
fig.text(161, 194, "− H_2", 13, OCHRE)
# initiation / termination
fig.text(60, 326, "Br_2", 15)
fig.arrow(52, 308, 52, 204, GREEN)
fig.arrow(66, 204, 66, 308, RED)
fig.text(44, 296, "1", 14, GREEN)
fig.text(76, 296, "5", 14, RED)

X, Y, W, H = 410, 290, 230, 230
R, E, T0 = 8.314462618, 70e3, 700.0
fig.text(X + W / 2, 22, "Explosion limits (model)", 15, weight="bold")


def p(T, l):                # T 660..860, log10(c/c0) -1.4..1.4
    return X + W * (T - 660) / 200, Y - H * (l + 1.4) / 2.8


def lim(T, sign):
    g = exp(-E / R * (1 / T - 1 / T0))
    return log10(g * (1 + sign * sqrt(max(0.0, 1 - 1 / g ** 2))))


Ts = [T0 + 160 * (i / 40) ** 2 for i in range(41)]
up = [p(T, lim(T, 1)) for T in Ts]
low = [p(T, lim(T, -1)) for T in Ts]
fig.path(low[::-1] + up, "none", 0, fill="#efd9c9")
fig.path(low, BLUE, 2.4, "8 4")
fig.path(up, RED, 2.6)
fig.line(X, Y, X + W + 4, Y)
fig.line(X, Y, X, Y - H - 4)
for T in (700, 750, 800, 850):
    fig.line(p(T, 0)[0], Y, p(T, 0)[0], Y + 5)
    fig.text(p(T, 0)[0], Y + 21, str(T), 13)
for v in (0.1, 1, 10):
    fig.line(X - 5, p(0, log10(v))[1], X, p(0, log10(v))[1])
    fig.text(X - 9, p(0, log10(v))[1] + 5, str(v), 13, anchor="end")
fig.text(*p(808, 0.03), "φ > 0", 15)
fig.text(*p(808, -0.17), "explosion", 14)
fig.text(*p(667, 0.28), "slow", 14, anchor="start")
fig.text(*p(710, 0.9), "second limit", 14, RED)
fig.text(*p(706, -0.72), "first limit", 14, BLUE)
fig.text(X + W / 2, Y + 45, "temperature / K", 13)
fig.text(X - 4, 46, "c / c_0", 14)
fig.save(__file__)
