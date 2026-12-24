"""Left: zero-point levels of a C-H and a C-D stretch in the same well, with the unequal climbs to a
transition state in which the stretch has disappeared. Right: k_H/k_D against the degree of transfer n of
H between two carbon atoms, from the real stretching frequency of a linear C-H-C transition state with
force constants f(1-n) and fn and an interaction constant that makes the other frequency zero.

Used by content/physical-chemistry/chemical-kinetics/kinetic-isotope-effect.md
"""
import sys
from math import exp, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

fig = Svg(660, 345)
# left: Gaussian barrier with a parabolic well; heights are not to scale (levels enlarged)
fig.text(165, 22, "Same well, unequal climbs", 15, weight="bold")


def p(x, e):
    return 40 + 250 * x, 290 - 210 * e


def v(x):                                       # well centred on 0.27, smooth join to a top at 0.75
    if x < 0.40:
        return 14 * (x - 0.27) ** 2
    a, b = 0.40, 0.75
    v0, s0 = 14 * 0.13 ** 2, 28 * 0.13
    t = (x - a) / (b - a)                       # cubic Hermite up to height 1, slope 0
    if x <= b:
        return (2*t**3 - 3*t**2 + 1) * v0 + (t**3 - 2*t**2 + t) * (b - a) * s0 + (3*t**2 - 2*t**3)
    return 1 - 5.5 * (x - b) ** 2


fig.path([p(i / 90, v(i / 90)) for i in range(2, 91)], INK, 2.4)
for e, c, name, dash, xa in ((0.23, RED, "H", None, 0.24), (0.23 * 0.734, BLUE, "D", "7 4", 0.33)):
    w = sqrt(e / 14)
    right = 0.27 + w if 0.27 + w < 0.40 else 0.402
    fig.line(*p(0.27 - w, e), *p(right, e), c, 2.4, dash)
    fig.text(*p(0.105, e - (0.0 if name == "H" else 0.045)), name, 15, c, "end", weight="bold")
    fig.arrow(*p(xa, e), *p(xa, 1), c, 2, dash)
fig.line(*p(0.2, 1), *p(0.95, 1), INK, 1, "2 4")
fig.text(*p(0.75, 1.05), "transition state", 14)
fig.text(*p(0.58, 0.2), "C–H or C–D well", 13, anchor="start")
fig.text(165, 322, "stretching of the bond (levels enlarged)", 13)
fig.raw(f'<text transform="translate(20 180) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">energy</text>')

# right: Westheimer curve
H, CC, KB, U = 6.62607015e-34, 2.99792458e10, 1.380649e-23, 1.66053907e-27
MH, MD, MC = 1.007825, 2.014102, 12.0
F = (2 * 3.141592653589793 * CC * 2900) ** 2 * U * MC * MH / (MC + MH)


def wn(f1, f2, m):                              # nonzero wavenumber of C-H-C in cm^-1
    lam = (f1 + f2) / (MC * U) + (sqrt(f1) - sqrt(f2)) ** 2 / (m * U)
    return sqrt(lam) / (2 * 3.141592653589793 * CC)


def kie(n, T):
    d = lambda a, b: wn(a, b, MH) - wn(a, b, MD)
    return exp(H * CC / (2 * KB * T) * (d(F, 0) - d(F * (1 - n), F * n)))


if __name__ == "__main__":
    print([round(kie(n, 298.15), 2) for n in (0, 0.1, 0.25, 0.5, 0.75, 1)], round(kie(0.5, 373.15), 2), wn(F/2, F/2, MH))
    X, Y, W, HH = 400, 285, 235, 225

    def q(n, k):
        return X + W * n, Y - HH * k / 7.5

    fig.text(X + W / 2, 22, "Position of the transition state", 15, weight="bold")
    fig.line(X, Y, X + W + 4, Y)
    fig.line(X, Y, X, Y - HH - 4)
    for n in (0, 0.25, 0.5, 0.75, 1):
        fig.line(q(n, 0)[0], Y, q(n, 0)[0], Y + 5)
        fig.text(q(n, 0)[0], Y + 21, str(n), 13)
    for k in range(0, 8):
        fig.line(X - 5, q(0, k)[1], X, q(0, k)[1])
        fig.text(X - 9, q(0, k)[1] + 5, str(k), 13, anchor="end")
    g = [(1 - (1 - 2 * i / 70) * sqrt(1 - 0.0 * i)) / 2 for i in range(71)]
    g = sorted(set([0, 0.002, 0.006, 0.012, 0.02, 0.98, 0.988, 0.994, 0.998, 1] + g))
    fig.line(*q(0, 1), *q(1, 1), INK, 1, "2 4")
    fig.path([q(n, kie(n, 298.15)) for n in g], RED, 2.6)
    fig.path([q(n, kie(n, 373.15)) for n in g], BLUE, 2.4, "8 4")
    fig.text(*q(0.5, 6.65), "298 K", 14, RED)
    fig.text(*q(0.5, 3.75), "373 K", 14, BLUE)
    fig.text(X + W / 2, Y + 45, "degree of hydrogen transfer n", 13)
    fig.text(X - 6, 46, "k_H / k_D", 14)
    fig.save(__file__)
