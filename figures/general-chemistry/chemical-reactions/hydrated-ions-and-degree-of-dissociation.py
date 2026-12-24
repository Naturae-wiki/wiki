"""(a) Hydrated sodium and chloride ions; (b) degree of dissociation of two weak acids and of a
strong electrolyte against concentration, from K = c a^2/(1 - a) with K = 1.8e-4 and 1.8e-5 (25 C).

Used in content/general-chemistry/chemical-reactions/electrolytes-in-solution.md
"""
import sys
from math import cos, log10, pi, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

fig = Svg(660, 370)


def water(x, y, axis):
    """Water with its O at (x, y); axis = direction from O to the middle of the two H (radians)."""
    for s in (-1, 1):
        a = axis + s * 52 * pi / 180
        fig.circle(x + 11 * cos(a), y + 11 * sin(a), 5, fill="#ffffff", stroke=INK, width=1.2)
    fig.circle(x, y, 8.5, fill=RED, stroke="none")


fig.text(140, 22, "(a) ions in water", 15, weight="bold")
# cation: O toward the ion. anion: one H of each water toward the ion
for k in range(5):
    a = (k * 72 - 90) * pi / 180
    water(140 + 38 * cos(a), 104 + 38 * sin(a), a)
fig.circle(140, 104, 19, fill="#cbd8e0", stroke=BLUE)
fig.text(140, 109, "Na^+", 14)
for k in range(6):
    a = (k * 60 - 90) * pi / 180
    water(140 + 53 * cos(a), 252 + 53 * sin(a), a + pi + 52 * pi / 180)
fig.circle(140, 252, 30, fill="#d5dfc6", stroke=GREEN)
fig.text(140, 257, "Cl^−", 14)
fig.circle(56, 351, 8.5, fill=RED, stroke="none")
fig.text(70, 356, "O (δ−)", 13, anchor="start")
fig.circle(156, 351, 5, fill="#ffffff", stroke=INK, width=1.2)
fig.text(167, 356, "H (δ+)", 13, anchor="start")

fig.text(470, 22, "(b) fraction present as ions", 15, weight="bold")
X = lambda c: 330 + (log10(c) + 4) * 72
Y = lambda a: 310 - a * 250
fig.line(X(1e-4), Y(0), X(1), Y(0))
fig.line(X(1e-4), Y(0), X(1e-4), Y(1.05))
for k in range(-4, 1):
    fig.line(X(10 ** k), Y(0), X(10 ** k), Y(0) + 5, width=1.2)
    fig.text(X(10 ** k), Y(0) + 20, f"10^{{{str(k).replace('-', '−')}}}" if k else "1", 13)
for k in range(0, 6):
    fig.line(X(1e-4) - 5, Y(k / 5), X(1e-4), Y(k / 5), width=1.2)
    fig.text(X(1e-4) - 9, Y(k / 5) + 5, f"{k / 5:.1f}", 13, anchor="end")
for K, color, dash in ((1.8e-4, GREEN, "9 5"), (1.8e-5, RED, None)):
    pts = []
    for i in range(61):
        c = 10 ** (-4 + i / 15)
        pts.append((X(c), Y((-K + sqrt(K * K + 4 * K * c)) / (2 * c))))
    fig.path(pts, color, 2.4, dash=dash)
fig.path([(X(1e-4), Y(1)), (X(1), Y(1))], BLUE, 2.4, dash="2 4")
fig.text(X(1), Y(1) + 20, "strong electrolyte (ideal)", 14, BLUE, "end")
fig.text(X(8e-4), Y(0.42), "methanoic acid", 14, GREEN, "start")
fig.text(X(1.15e-4), Y(0.035), "ethanoic acid", 14, RED, "start")
fig.text(X(1e-2), 352, "concentration c / (mol/L)", 14)
fig.raw(f'<g transform="translate(286 {Y(0.5):.0f}) rotate(-90)">')
fig.text(0, 0, "degree of dissociation α", 14)
fig.raw("</g>")
fig.save(__file__)
