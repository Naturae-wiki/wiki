"""Computed multiplets of an ethyl group (quartet and triplet) and a Karplus curve for vicinal protons.

Used by: analytical-chemistry/spectroscopic-analysis/spin-spin-coupling-in-nmr
"""
import sys
from math import cos, exp, pi, radians, comb
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 340, font=13)
J = 7.0                                   # Hz
fig.text(165, 22, "Ethyl group, J = 7 Hz", weight="bold")


def multiplet(x0, n, area, label):
    """n equivalent neighbours: n + 1 Lorentzian lines with binomial weights, 5 px per Hz."""
    lines = [(J * (k - n / 2), area * comb(n, k) / 2 ** n) for k in range(n + 1)]
    f = lambda v: sum(a / (1 + ((v - c) / 0.7) ** 2) for c, a in lines)
    vs = sorted([-15 + 30 * i / 90 for i in range(91)] + [c for c, _ in lines])
    fig.path([(x0 + 5 * v, 270 - 95 * f(v)) for v in vs], width=1.6)
    for c, a in lines:
        fig.text(x0 + 5 * c, 262 - 95 * f(c), str(comb(n, round(c / J + n / 2))))
    y = 288
    fig.line(x0 + 5 * lines[0][0], y, x0 + 5 * lines[1][0], y, color=RED)
    for c, _ in lines[:2]:
        fig.line(x0 + 5 * c, y - 5, x0 + 5 * c, y + 5, color=RED)
    fig.text(x0 + 2.5 * (lines[0][0] + lines[1][0]), y + 20, "J", color=RED, italic=True)
    fig.text(x0, 330, label)


multiplet(85, 3, 2, "CH_2: 3 neighbours")
multiplet(245, 2, 3, "CH_3: 2 neighbours")

# Karplus curve 3J = A cos^2 + B cos + C with A = 7.8, B = -1.1, C = 1.4 Hz (illustrative values)
K = lambda a: 7.8 * cos(radians(a)) ** 2 - 1.1 * cos(radians(a)) + 1.4
X, Y = lambda a: 390 + a / 180 * 235, lambda j: 280 - j * 20
fig.text(507, 22, "Vicinal coupling and dihedral angle", weight="bold")
fig.path([(X(a), Y(K(a))) for a in range(0, 181, 3)], color=BLUE, width=2.2)
fig.line(390, 280, 625, 280)
fig.line(390, 280, 390, 60)
for a in range(0, 181, 60):
    fig.line(X(a), 280, X(a), 286)
    fig.text(X(a), 302, f"{a}°")
for j in range(0, 11, 2):
    fig.line(384, Y(j), 390, Y(j))
    fig.text(380, Y(j) + 5, str(j), anchor="end")
fig.text(507, 328, "H–C–C–H dihedral angle φ")
fig.text(396, 50, "^3J / Hz", anchor="start")
for a in (60, 180):
    fig.circle(X(a), Y(K(a)), 5, fill=RED, stroke=RED)
fig.text(X(66), Y(4.5), "gauche", color=RED, anchor="start")
fig.text(X(66), Y(3.7), f"{K(60):.1f} Hz", color=RED, anchor="start")
fig.text(X(180) + 6, Y(K(180)) - 12, f"anti, {K(180):.1f} Hz", color=RED, anchor="end")
fig.save(__file__)
