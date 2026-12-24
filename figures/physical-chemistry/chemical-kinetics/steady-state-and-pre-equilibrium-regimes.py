"""Exact solution of A <-> I -> P in the two limiting regimes, with the approximate curves for [I].

Left: steady state (k1, k-1, k2 = 1, 10, 40 s^-1). Right: pre-equilibrium (10, 20, 1 s^-1).
Used by content/physical-chemistry/chemical-kinetics/steady-state-approximation.md
"""
import sys
from math import exp, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN


def exact(k1, km, k2):
    """Return t -> ([A], [I], [P]) with [A]_0 = 1 (roots of the 2x2 linear system)."""
    s = k1 + km + k2
    d = sqrt(s * s - 4 * k1 * k2)
    l1, l2 = (s - d) / 2, (s + d) / 2

    def f(t):
        i = k1 / (l2 - l1) * (exp(-l1 * t) - exp(-l2 * t))
        a = ((km + k2 - l1) * exp(-l1 * t) - (km + k2 - l2) * exp(-l2 * t)) / (l2 - l1)
        return a, i, 1 - a - i
    return f


fig = Svg(660, 330)
Y0, H, W = 270, 215, 255


def panel(x0, k, tmax, scale, approx, title, sub, ticks):
    def pt(t, c):
        return x0 + W * t / tmax, Y0 - H * c
    f = exact(*k)
    ts = [tmax * (n / 60) ** 2 for n in range(61)]  # denser at short times
    fig.line(x0, Y0, x0 + W + 8, Y0)
    fig.line(x0, Y0, x0, Y0 - H - 8)
    for t in ticks:
        x, y = pt(t, 0)
        fig.line(x, y, x, y + 5)
        fig.text(x, y + 20, f"{t:g}", 13)
    for c in (0, 0.5, 1):
        x, y = pt(0, c)
        fig.line(x - 5, y, x, y)
        fig.text(x - 9, y + 5, f"{c:g}", 13, anchor="end")
    fig.path([pt(t, f(t)[0]) for t in ts], INK)
    fig.path([pt(t, f(t)[2]) for t in ts], GREEN)
    fig.path([pt(t, scale * f(t)[1]) for t in ts], RED, 2.4)
    fig.path([pt(t, scale * approx(t, f)) for t in ts], BLUE, 2, "6 5")
    fig.text(x0 + W / 2, 20, title, 15, weight="bold")
    fig.text(x0 + W / 2, 39, sub, 13)
    fig.text(x0 + W / 2, Y0 + 42, "time / s", 13)
    return pt


p = panel(50, (1, 10, 40), 4, 25, lambda t, f: f(t)[0] / 50, "Steady state",
          "k_1 = 1, k_{−1} = 10, k_2 = 40 s^{−1}", (0, 1, 2, 3, 4))
fig.text(*p(0.42, 0.79), "[A]", 14, INK, "start")
fig.text(*p(1.8, 0.85), "[P]", 14, GREEN, "end")
fig.text(*p(1.75, 0.47), "25 × [I]: exact (solid),", 13, RED, "start")
fig.text(*p(1.75, 0.38), "steady state (dashed)", 13, BLUE, "start")
fig.line(*p(1.7, 0.4), *p(1.25, 0.19), RED, 1)

K = 0.5
p = panel(385, (10, 20, 1), 10, 1, lambda t, f: K / (1 + K) * exp(-1 * K / (1 + K) * t), "Pre-equilibrium",
          "k_1 = 10, k_{−1} = 20, k_2 = 1 s^{−1}", (0, 2, 4, 6, 8, 10))
fig.text(*p(0.45, 0.62), "[A]", 14, INK, "start")
fig.text(*p(4.6, 0.86), "[P]", 14, GREEN, "end")
fig.text(*p(4.1, 0.47), "[I]: exact (solid),", 13, RED, "start")
fig.text(*p(4.1, 0.38), "pre-equilibrium (dashed)", 13, BLUE, "start")
fig.line(*p(4.0, 0.4), *p(2.4, 0.165), RED, 1)
fig.raw(f'<text transform="translate(14 {Y0 - H / 2:.0f}) rotate(-90)" font-size="13" text-anchor="middle" '
        f'fill="{INK}">concentration / [A] at start</text>')
fig.save(__file__)
