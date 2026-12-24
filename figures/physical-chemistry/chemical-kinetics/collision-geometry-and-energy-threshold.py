"""Left: impact parameter and line of centres of two spheres at contact. Right: distribution of the
relative kinetic energy of colliding pairs, with the reactive part for a threshold of 3 k_B T.

Used by content/physical-chemistry/chemical-kinetics/collision-theory.md
"""
import sys
from math import exp, hypot
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 330)

# left panel: B at rest, A arriving from the left with impact parameter b
bx, by, rA, rB, b = 215, 190, 34, 50, 48
d = rA + rB
ax, ay = bx - (d * d - b * b) ** 0.5, by - b
fig.text(160, 20, "Two spheres at contact", 15, weight="bold")
fig.raw(f'<circle cx="{bx}" cy="{by}" r="{d}" fill="none" stroke="{OCHRE}" stroke-width="1.4" stroke-dasharray="5 4"/>')
fig.circle(bx, by, rB, "#e7edf1", BLUE, 1.8)
fig.circle(ax, ay, rA, "#f3e3df", RED, 1.8)
fig.line(20, by, bx, by, INK, 1.1, "4 4")
fig.line(20, ay, ax, ay, INK, 1.1, "4 4")
fig.arrow(48, ay, ax - rA - 4, ay, RED, 2.4)
fig.text(50, ay - 12, "v_{rel}", 14, RED)
fig.arrow(38, by, 38, ay, INK, 1.2, both=True)
fig.text(46, (ay + by) / 2 + 5, "b", 14, INK, "start", italic=True)
fig.line(ax, ay, bx, by, INK, 1.6)
fig.circle(ax, ay, 2.5, INK)
fig.circle(bx, by, 2.5, INK)
fig.text((ax + bx) / 2 + 12, (ay + by) / 2 - 8, "d", 14, INK, "start", italic=True)
fig.text(ax - 3, ay - 12, "A", 15, RED)
fig.text(bx + 14, by + 24, "B", 15, BLUE)
fig.text(160, 300, "collision if b < d;  σ = πd^2 (dashed circle)", 13)
fig.text(160, 320, "only motion along d pushes A into B", 13)

# right panel, energies in units of k_B T
X, Y0, W, H, emax, pmax, e0 = 375, 265, 265, 205, 8, 0.4, 3


def q(e, y):
    return X + W * e / emax, Y0 - H * y / pmax


fig.text(X + W / 2, 20, "Energies of colliding pairs", 15, weight="bold")
es = [e0 + (emax - e0) * n / 40 for n in range(41)]
fig.path([q(e, (e - e0) * exp(-e)) for e in es] + [q(emax, 0)], RED, 1.6, fill="#dcb3aa", close=True)
fig.path([q(emax * n / 80, emax * n / 80 * exp(-emax * n / 80)) for n in range(81)], BLUE, 2.4)
fig.line(X, Y0, X + W + 8, Y0)
fig.line(X, Y0, X, Y0 - H - 8)
for e in range(0, 9, 2):
    fig.line(q(e, 0)[0], Y0, q(e, 0)[0], Y0 + 5)
    fig.text(q(e, 0)[0], Y0 + 20, str(e), 13)
for y in (0, 0.2, 0.4):
    fig.line(X - 5, q(0, y)[1], X, q(0, y)[1])
    fig.text(X - 9, q(0, y)[1] + 5, f"{y:g}", 13, anchor="end")
fig.line(*q(e0, 0), *q(e0, 0.27), OCHRE, 1.6, "5 4")
fig.text(q(e0, 0)[0], q(0, 0.28)[1], "threshold ε_0 = 3 k_BT", 13, OCHRE, "start")
fig.text(*q(1.6, 0.352), "all collisions, x e^{−x}", 13, BLUE, "start")
fig.text(*q(4.75, 0.16), "energy enough", 13, RED, "start")
fig.text(q(4.75, 0)[0], q(0, 0.16)[1] + 16, "along d: 5.0%", 13, RED, "start")
fig.line(q(5.4, 0)[0], q(0, 0.16)[1] + 21, *q(4.5, 0.009), RED, 1)
fig.text(X + W / 2, Y0 + 44, "relative kinetic energy, x = ε / k_BT", 13)
fig.save(__file__)
