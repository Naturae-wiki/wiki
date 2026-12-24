"""Left: cost of M+(g), loss of hydration enthalpy and their sum, relative to lithium. Right: E°(M+/M) = ΔfG°/F.

Data (kJ/mol): sublimation, ΔfH° and ΔfG° of the aqueous ions from Chemistry 2e (module m68865); Rb^+ and Cs^+
from the CODATA key values (ΔfG° via the entropies), since the Chemistry 2e entries are off; Rb and Cs atoms and all
first ionisation energies in eV from the Python package mendeleev.
Used by inorganic-chemistry/main-group-elements/alkali-metals.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

F = 96.4853
DATA = {"Li": (159.3, 5.39172, -278.5, -293.3), "Na": (107.5, 5.13908, -240.1, -261.9), "K": (89.0, 4.34066, -252.4, -283.3),
        "Rb": (80.9, 4.17713, -251.1, -284.0), "Cs": (76.5, 3.89391, -258.0, -291.5)}
cost = [s + i * F for s, i, _, _ in DATA.values()]
aq = [h for _, _, h, _ in DATA.values()]
dcost = [c - cost[0] for c in cost]
total = [h - aq[0] for h in aq]
dhyd = [t - c for t, c in zip(total, dcost)]
E0 = [g / F for *_, g in DATA.values()]


def s(v, d=0):
    return f"{v:+.{d}f}".replace("-", "−").replace("+0", "0") if round(v) == 0 else f"{v:+.{d}f}".replace("-", "−")


fig = Svg(660, 400)
fig.text(200, 22, "Change from lithium, ΔH / (kJ/mol)", 14, weight="bold")


def x(i):
    return 70 + i * 72


def y(v):
    return 200 - v * 0.52


for t in (-200, -100, 0, 100, 200):
    fig.line(50, y(t), 375, y(t), INK if t == 0 else "#ddd6ca", 1.2 if t == 0 else 0.8)
    fig.text(44, y(t) + 4.5, s(t), 13, anchor="end")
for vals, c, dash in ((dhyd, BLUE, "2 5"), (dcost, RED, "8 5"), (total, INK, None)):
    fig.path([(x(i), y(v)) for i, v in enumerate(vals)], c, 2.2, dash)
    for i, v in enumerate(vals):
        fig.circle(x(i), y(v), 3.6, fill=c, stroke=c)
for i, k in enumerate(DATA):
    fig.text(x(i), 360, k, 15, weight="bold")
fig.text(150, y(222), "less heat of hydration", 13, BLUE)
fig.text(155, y(-240), "cheaper gaseous ion", 13, RED)
fig.text(250, y(62), "sum: M(s) → M^+(aq)", 13)
fig.text(x(4) + 4, y(dhyd[4]) - 9, s(dhyd[4]), 13, BLUE)
fig.text(x(4) + 4, y(dcost[4]) + 20, s(dcost[4]), 13, RED)

fig.line(392, 20, 392, 385, "#c9c0b3", 1)
fig.text(528, 22, "E°(M^+/M) / V", 14, weight="bold")


def ye(v):
    return 60 + (-2.6 - v) / 0.5 * 270


for t in (-2.6, -2.7, -2.8, -2.9, -3.0, -3.1):
    fig.line(446, ye(t), 645, ye(t), "#ddd6ca", 0.8)
    fig.text(440, ye(t) + 4.5, s(t, 1), 13, anchor="end")
for i, (k, e) in enumerate(zip(DATA, E0)):
    px = 464 + i * 41
    fig.circle(px, ye(e), 5, fill=INK)
    fig.text(px, ye(e) + 22, s(e, 2), 13)
    fig.text(px, 360, k, 15, weight="bold")
fig.text(546, 382, "lower = stronger reductant", 13)
fig.save(__file__)
