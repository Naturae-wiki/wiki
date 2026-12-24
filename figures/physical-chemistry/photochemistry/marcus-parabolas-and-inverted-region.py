"""Left: Gibbs energy of the reactant state and of three product states (reaction Gibbs energy 0, -L and
-1.6 L, with L the reorganisation energy) along the solvent and bond coordinate; dots mark the crossings.
Right: log10 of the rate constant against -dG from the Marcus equation, for L = 100 kJ/mol, a coupling of
1 meV and 298.15 K.

Used by content/physical-chemistry/photochemistry/marcus-theory.md
"""
import sys
from math import log10, log, pi, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 370)

# left: energies in units of the reorganisation energy
X, W, YB, H, lo, hi = 34, 300, 318, 268, -1.75, 1.15


def p(x, g):
    return X + W * (x + 0.95) / 3, YB - H * (g - lo) / (hi - lo)


def parabola(x0, g0, c, w, dash=None):
    a = sqrt(1.05 - g0)
    pts = [(x0 - a + 2 * a * i / 80) for i in range(81)]
    fig.path([p(x, g0 + (x - x0) ** 2) for x in pts if -0.95 <= x <= 2.05], c, w, dash)


fig.text(X + W / 2, 22, "Crossing of the energy curves", 15, weight="bold")
fig.arrow(X, YB, X, YB - H - 8)
fig.arrow(X, YB, X + W + 8, YB)
CASES = ((0, BLUE, "8 4", "a"), (-1, GREEN, "2 4", "b"), (-1.6, RED, "10 3 2 3", "c"))
parabola(0, 0, INK, 2.8)
for g0, c, dash, name in CASES:
    parabola(1, g0, c, 2.2, dash)
    xs = (1 + g0) / 2
    fig.circle(*p(xs, xs * xs), 4.5, fill=c, stroke=c)
    fig.text(p(1, 0)[0], p(1, g0)[1] - 9, name, 15, c, weight="bold")
fig.text(p(-0.42, 0)[0], p(0, 1.08)[1] - 4, "reactants", 14, INK)
fig.text(p(1.5, 0)[0], p(0, 1.08)[1] - 4, "products", 14, INK)
fig.text(X + W / 2, YB + 22, "solvent and bond coordinate x", 13)
fig.raw(f'<text transform="translate({X - 12} {YB - H / 2}) rotate(-90)" font-size="13" text-anchor="middle" '
        f'fill="{INK}">Gibbs energy</text>')

# right
KB, HB, E, NA, R, T = 1.380649e-23, 1.054571817e-34, 1.602176634e-19, 6.02214076e23, 8.314462618, 298.15
A = 2 * pi / HB * (1e-3 * E) ** 2 / sqrt(4 * pi * 1e5 / NA * KB * T)


def lk(d):  # d = -dG in kJ/mol
    return log10(A) - (100 - d) ** 2 / 400 * 1e3 / (R * T * log(10))


X2, W2, Y2, H2 = 410, 232, 300, 250


def q(d, y):
    return X2 + W2 * d / 200, Y2 - H2 * (y - 5) / 7


fig.text(X2 + W2 / 2, 22, "Rate against driving force", 15, weight="bold")
fig.rect(*q(100, 12), W2 / 2, H2, fill="#efe6d2", stroke="none")
fig.line(X2, Y2, X2 + W2, Y2)
fig.line(X2, Y2, X2, Y2 - H2)
for d in range(0, 201, 50):
    fig.line(q(d, 5)[0], Y2, q(d, 5)[0], Y2 + 5)
    fig.text(q(d, 5)[0], Y2 + 20, str(d), 13)
for y in range(5, 13):
    fig.line(X2 - 5, q(0, y)[1], X2, q(0, y)[1])
    fig.text(X2 - 8, q(0, y)[1] + 5, str(y), 13, anchor="end")
fig.path([q(2 * i, lk(2 * i)) for i in range(101)], INK, 2.6)
for (g0, c, dash, name), dx in zip(CASES, (13, 0, 14)):
    a, b = q(-100 * g0, lk(-100 * g0))
    fig.circle(a, b, 4.5, fill=c, stroke=c)
    fig.text(a + dx, b + (16 if name == "a" else 22 if name == "b" else 0), name, 15, c, weight="bold")
fig.text(q(50, 0)[0], q(0, 11.4)[1], "normal", 14)
fig.text(q(150, 0)[0], q(0, 11.4)[1], "inverted", 14)
fig.text(X2 + W2 / 2, Y2 + 42, "−Δ_rG° / (kJ/mol)", 13)
fig.raw(f'<text transform="translate({X2 - 36} {Y2 - H2 / 2}) rotate(-90)" font-size="13" text-anchor="middle" '
        f'fill="{INK}">log₁₀ (k / s⁻¹)</text>')
fig.save(__file__)
