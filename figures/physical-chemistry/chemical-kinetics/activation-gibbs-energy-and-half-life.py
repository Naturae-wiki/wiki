"""Left: Gibbs energy profile of an elementary step. Right: half-life of a first-order reaction
against the Gibbs energy of activation from the Eyring equation, at 298.15 K and 373.15 K.

Used by content/physical-chemistry/chemical-kinetics/transition-state-theory.md
"""
import sys
from math import cos, log, log10, pi
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 340)
KB, HP, R = 1.380649e-23, 6.62607015e-34, 8.314462618

# left: smooth steps between reactants (0), transition state (1) and products (-0.35)
X, Y0, W = 40, 284, 260


def g(s):  # reaction coordinate 0..1
    if s < 0.18:
        return 0
    if s < 0.5:
        return (1 - cos(pi * (s - 0.18) / 0.32)) / 2
    if s < 0.82:
        return 1 - 1.35 * (1 - cos(pi * (s - 0.5) / 0.32)) / 2
    return -0.35


def p(s, y):
    return X + W * s, 215 - 130 * y


fig.text(X + W / 2, 20, "One elementary step", 15, weight="bold")
fig.arrow(X, Y0 + 5, X, 50)
fig.arrow(X, Y0 + 5, X + W + 14, Y0 + 5)
fig.path([p(n / 80, g(n / 80)) for n in range(81)], BLUE, 2.6)
fig.text(*p(0.09, -0.15), "A + B", 14)
fig.text(*p(0.9, -0.48), "products", 14)
fig.text(*p(0.5, 1.1), "activated complex", 14, RED)
fig.line(*p(0.2, 0), *p(0.66, 0), INK, 1, "4 4")
fig.line(*p(0.16, 1), *p(0.95, 1), INK, 1, "4 4")
fig.line(*p(0.54, -0.35), *p(0.82, -0.35), INK, 1, "4 4")
fig.arrow(*p(0.2, 0.02), *p(0.2, 1), RED, 1.6)
fig.text(*p(0.17, 0.55), "Δ^‡G°", 14, RED, "end")
fig.arrow(*p(0.88, -0.33), *p(0.88, 1), GREEN, 1.6)
fig.text(*p(0.91, 0.5), "Δ^‡G°", 14, GREEN, "start")
fig.text(*p(0.91, 0.36), "reverse", 13, GREEN, "start")
fig.arrow(*p(0.6, 0), *p(0.6, -0.35), OCHRE, 1.6)
fig.text(*p(0.57, -0.22), "Δ_rG°", 14, OCHRE, "end")
fig.text(X + W / 2, Y0 + 27, "reaction coordinate", 13)
fig.raw(f'<text transform="translate(22 165) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">'
        'standard Gibbs energy</text>')

# right: log10(t_half / s) from 60 to 130 kJ/mol
X2, Y2, W2, H2, lo, hi = 420, 280, 220, 235, -6, 10


def q(G, y):
    return X2 + W2 * (G - 60) / 70, Y2 - H2 * (y - lo) / (hi - lo)


def lt(G, T):
    return log10(log(2) * HP / (KB * T)) + G * 1e3 / (R * T * log(10))


fig.text(X2 + W2 / 2 - 10, 20, "Half-life from the Eyring equation", 15, weight="bold")
fig.line(X2, Y2, X2 + W2 + 6, Y2)
fig.line(X2, Y2, X2, Y2 - H2 - 6)
for G in range(60, 131, 20):
    fig.line(q(G, lo)[0], Y2, q(G, lo)[0], Y2 + 5)
    fig.text(q(G, lo)[0], Y2 + 20, str(G), 13)
yr = 365.25 * 86400
for name, sec in (("1 μs", 1e-6), ("1 ms", 1e-3), ("1 s", 1), ("1 min", 60), ("1 h", 3600), ("1 day", 86400),
                  ("1 year", yr), ("100 years", 100 * yr)):
    y = q(60, log10(sec))[1]
    fig.line(X2, y, X2 + W2, y, "#cfc8bb", 0.9)
    fig.text(X2 - 6, y + 5, name, 13, anchor="end")
for T, c, dash in ((298.15, BLUE, None), (373.15, RED, "8 4")):
    fig.path([q(G, lt(G, T)) for G in (60, 130) if lt(G, T) <= hi] if lt(130, T) <= hi else
             [q(60, lt(60, T)), q((hi - lt(0, T)) * R * T * log(10) / 1e3, hi)], c, 2.4, dash)
fig.text(*q(97, 6.2), "298 K", 14, BLUE, "end")
fig.text(*q(108, 0.4), "373 K", 14, RED, "start")
fig.text(X2 + W2 / 2, Y2 + 42, "Δ^‡G° / (kJ/mol)", 13)
fig.save(__file__)
