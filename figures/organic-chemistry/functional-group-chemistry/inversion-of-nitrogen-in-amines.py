"""Energy during the inversion of a trialkylamine: a double well with a barrier of 29 kJ/mol, with the two pyramidal
mirror forms and the planar transition state.
Used by organic-chemistry/functional-group-chemistry/amines."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 470)
B = 29.0                       # barrier, kJ/mol
L, W, Y0, S = 80, 540, 385, 5.0  # S pixels for 1 kJ/mol
x = lambda q: L + (q + 1.6) / 3.2 * W
y = lambda e: Y0 - S * e
E = lambda q: B * (q * q - 1) ** 2   # q: height of N above the plane of the three carbons, relative to the minimum


def lobe(cx, cy, up, dots=(-3.5, 3.5)):
    s = -1 if up else 1
    fig.raw(f'<ellipse cx="{cx:.1f}" cy="{cy + 24 * s:.1f}" rx="8" ry="14" fill="#dbe6ee" stroke="{BLUE}" stroke-width="1.4"/>')
    for d in dots:
        fig.circle(cx + d, cy + 26 * s, 2, BLUE, BLUE, 0.5)


def pyramid(cx, cy, up):
    """Lone pair up (up=True) or down; the other form is the reflection in a horizontal plane."""
    k = -1 if up else 1
    lobe(cx, cy, up)
    fig.molecule([("N", 0, 0), ("<R^1", -0.95, 0.42 * k), ("R^2", 0.35, 0.95 * k), ("R^3", 0.95, 0.42 * k)],
                 [(0, 1, 1), (0, 2, "wedge"), (0, 3, "hash")], cx, cy - 0.475 * 38 * k, scale=38)


fig.line(L, 60, L, Y0 + 12)
for e in (0, 10, 20, 30):
    fig.line(L - 5, y(e), L, y(e))
    fig.text(L - 10, y(e) + 5, str(e), 13, anchor="end")
fig.raw(f'<text x="28" y="290" font-size="14" fill="{INK}" text-anchor="middle" transform="rotate(-90 28 290)">energy / kJ mol⁻¹</text>')
pts = [-1.46 + 2.92 * i / 90 for i in range(91)]
fig.path([(x(q), y(E(q))) for q in pts], INK, 2.4)
fig.line(L, y(0), L + W, y(0), "#b9b0a3", 1, "4 4")
fig.arrow(x(0), y(0), x(0), y(B) + 3, RED)
fig.arrow(x(0), y(B) + 14, x(0), y(0), RED)
fig.text(x(0) + 10, y(12), "about 29", 14, RED, "start")
fig.line(L, Y0 + 12, L + W, Y0 + 12)
for q, s in ((-1, "below the plane"), (0, "in the plane"), (1, "above the plane")):
    fig.line(x(q), Y0 + 12, x(q), Y0 + 17)
    fig.text(x(q), Y0 + 34, s, 13)
fig.text(L + W / 2, Y0 + 62, "position of N relative to the three carbon atoms bound to it", 14)
pyramid(x(-1), 262, False)
pyramid(x(1), 282, True)
# planar transition state
cx, cy = x(0), 122
for up in (True, False):
    lobe(cx, cy, up, (0,))
fig.molecule([("N", 0, 0), ("<R^1", -1.15, 0), ("R^2", 0.6, -0.6), ("R^3", 1.0, 0.35)],
             [(0, 1, 1), (0, 2, "wedge"), (0, 3, "hash")], cx - 0.075 * 38, cy + 0.125 * 38, scale=38)
fig.text(cx, 42, "planar transition state, N sp^2", 14, weight="bold")
fig.text(cx, 62, "one lone pair, half on each side", 13, BLUE)
fig.text(x(-1), 172, "one form", 14, weight="bold")
fig.text(x(1), 172, "its mirror image", 14, weight="bold")
fig.save(__file__)
