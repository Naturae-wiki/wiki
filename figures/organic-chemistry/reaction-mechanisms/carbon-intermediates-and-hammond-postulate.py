"""Top: shape and frontier orbital of a carbocation, a carbon radical and a carbanion (methyl as example).
Bottom: energy along one step from two crossing parabolas, E = L x^2 and E = L (x - 1)^2 + dE with L = 240 kJ/mol,
for dE = -60, 0, +60 kJ/mol; the crossing, taken as the transition state, moves toward the higher-energy side.
Used by organic-chemistry/reaction-mechanisms/carbocations-carbanions-and-radicals."""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, PAPER

fig = Svg(660, 560)


def lobe(x, y, up, length, width, color, fill):
    """Drop-shaped orbital lobe starting at the nucleus."""
    s = -1 if up else 1
    pts = [(x + width * sin(t) * (1 - cos(t)) / 1.3, y + s * length * (1 - cos(t)) / 2) for t in [2 * pi * k / 28 for k in range(29)]]
    fig.path(pts, color, 1.6, None if fill != "none" else "4 3", fill)


def flat(x, y):
    fig.molecule([("", 0, 0), ("<H", -1.15, 0), ("H", 0.95, -0.42), ("H", 0.8, 0.42)], [(0, 1, 1), (0, 2, "wedge"), (0, 3, "hash")],
                 x - 6, y, scale=50)


Y = 112
for x, name, sign in ((110, "Carbocation", "+"), (330, "Radical", "•"), (550, "Carbanion", "−")):
    fig.text(x, 22, name, 15, weight="bold")
lobe(110, Y, True, 62, 17, RED, "none")
lobe(110, Y, False, 62, 17, RED, "none")
flat(110, Y)
fig.text(139, 66, "+", 18, RED, weight="bold")
lobe(330, Y, True, 62, 17, GREEN, "#dfe8d3")
lobe(330, Y, False, 62, 17, GREEN, "#dfe8d3")
flat(330, Y)
fig.circle(330, 72, 2.6, INK, INK)
lobe(550, Y - 8, True, 66, 21, BLUE, "#d5e1ea")
c = (550, Y - 8)
fig.line(*c, 505, Y + 22)
fig.raw(f'<polygon points="550,{Y - 8} 562,{Y + 42} 552,{Y + 44}" fill="{INK}"/>')
for k in range(1, 7):
    t, h = k / 6, 5 * k / 6
    px, py = 550 + 44 * t, Y - 8 + 26 * t
    fig.line(px + 0.5 * h, py - 0.86 * h, px - 0.5 * h, py + 0.86 * h, INK, 1.4)
fig.text(496, Y + 33, "H", 15)
fig.text(559, Y + 60, "H", 15)
fig.text(605, Y + 29, "H", 15)
fig.circle(545, 58, 2.4, INK, INK)
fig.circle(555, 58, 2.4, INK, INK)
fig.text(578, 62, "−", 18, BLUE, weight="bold")
for x, a, b in ((110, "6 valence electrons, flat", "empty p orbital"), (330, "7 valence electrons, flat", "one electron in the p orbital"),
                (550, "8 valence electrons, pyramid", "lone pair in an sp^3-like orbital")):
    fig.text(x, 196, a, 13)
    fig.text(x, 213, b, 13)

fig.line(14, 230, 646, 230, "#d0c7ba", 1)
fig.text(330, 253, "Position of the transition state in one step", 15, weight="bold")
L = 240
x0, x1 = 120, 470


def X(q):
    return x0 + (x1 - x0) * q


def Yy(e):
    return 430 - 1.25 * e


fig.line(x0, 272, x0, 516)
fig.text(x0 + 8, 282, "energy, kJ/mol", 13, anchor="start")
for e in (-50, 0, 50, 100):
    fig.line(x0 - 4, Yy(e), x0, Yy(e))
    fig.text(x0 - 8, Yy(e) + 5, str(e).replace("-", "−"), 13, anchor="end")
fig.line(x0, 516, x1, 516)
fig.text(x0, 534, "reactant (0)", 13, anchor="start")
fig.text(x1, 534, "product (1)", 13)
fig.text((x0 + x1) / 2 + 10, 552, "progress x along the step", 13)
for dE, col, dash, lab in ((60, RED, "7 4", "uphill by 60: late"), (0, INK, None, "level: halfway"), (-60, BLUE, "2 3", "downhill by 60: early")):
    xt = 0.5 + dE / (2 * L)
    left = [(X(q), Yy(L * q * q)) for q in [xt * k / 24 for k in range(25)]]
    right = [(X(q), Yy(L * (1 - q) ** 2 + dE)) for q in [xt + (1 - xt) * k / 24 for k in range(1, 25)]]
    fig.path(left + right, col, 2.2, dash)
    et = L * xt * xt
    fig.circle(X(xt), Yy(et), 4.5, col, col)
    fig.text(X(xt) - 9, Yy(et) - 5, f"x = {xt:.3f}".rstrip("0"), 13, col, "end")
    fig.text(x1 + 12, Yy(dE) + 5, lab, 13, col, "start")
fig.save(__file__)
