"""Left: Gibbs energy per atom of the oxidation states of oxygen and sulfur in acid (Frost diagram), 25 °C.
Right: resonance forms of ozone, the ring of S8 seen from above, sulfuric acid.

Energies from Chemistry 2e: Gibbs energies of formation (m68865), potentials of O2/H2O2 and S/H2S (m68870).
Used by inorganic-chemistry/main-group-elements/oxygen-group.
"""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

W, F = -237.1, 96.485
O = [(-2, W, "H_2O"), (-1, -F * 0.695, "H_2O_2"), (0, 0, "O_2")]
S = [(-2, -2 * F * 0.142, "H_2S"), (0, 0, "S_8"), (2, (-522.5 - 3 * W) / 2, "S_2O_3^{2−}"),
     (4, -300.1 - 2 * W, "SO_2"), (6, -752.87 - 4 * W, "HSO_4^−")]

fig = Svg(660, 380)
X = lambda n: 100 + 40 * (n + 2)
Y = lambda g: 178 - 0.6 * g
fig.text(35, 24, "Gibbs energy per atom / (kJ/mol)", 14, weight="bold", anchor="start")
fig.line(70, Y(235), 70, Y(-260))
for g in (-200, -100, 0, 100, 200):
    fig.line(65, Y(g), 70, Y(g))
    fig.text(61, Y(g) + 5, str(g).replace("-", "−"), 13, anchor="end")
fig.line(70, Y(0), 440, Y(0), "#c9c0b3", 1)
fig.line(70, Y(-260), 440, Y(-260))
for n in range(-2, 7):
    fig.line(X(n), Y(-260), X(n), Y(-260) + 5)
    fig.text(X(n), Y(-260) + 20, f"{n:+d}".replace("-", "−") if n else "0", 13)
fig.text(255, 373, "oxidation number", 13)
fig.line(X(-2), Y(W), X(0), Y(0), BLUE, 1, "2 4")
off = {"H_2O": (12, 6, "start"), "H_2O_2": (-9, 8, "end"), "O_2": (8, 20, "start"), "H_2S": (4, -24, "middle"),
       "S_8": (-4, -10, "end"), "S_2O_3^{2−}": (10, 14, "start"), "SO_2": (0, -12, "middle"),
       "HSO_4^−": (-2, -12, "middle")}
for data, c, dash in ((S, RED, None), (O, BLUE, "7 4")):
    fig.path([(X(n), Y(g)) for n, g, _ in data], c, 2, dash)
    for n, g, name in data:
        fig.circle(X(n), Y(g), 4, c, c)
        dx, dy, a = off[name]
        fig.text(X(n) + dx, Y(g) + dy, name, 14, c, a)
fig.text(X(1), Y(120), "sulfur", 14, RED, italic=True)
fig.text(X(0) - 8, Y(-140), "oxygen", 14, BLUE, "start", italic=True)

fig.line(455, 20, 455, 365, "#c9c0b3", 1)
OZ = [("O", -0.87, 0), ("O", 0, 0.5), ("O", 0.87, 0)]
for x, k, (a, b) in ((505, (2, 1), ("", "−")), (610, (1, 2), ("−", ""))):
    p = fig.molecule(OZ, [(0, 1, k[0]), (1, 2, k[1])], x, 55, 34)
    fig.text(p[1][0], p[1][1] - 10, "+", 13)
    fig.text(p[0][0], p[0][1] + 22, a, 14) if a else fig.text(p[2][0], p[2][1] + 22, b, 14)
fig.arrow(546, 58, 570, 58, both=True)
fig.text(557, 112, "ozone, two resonance forms", 13)
ring = [(557 + 40 * cos((k + 0.5) * pi / 4), 177 + 40 * sin((k + 0.5) * pi / 4)) for k in range(8)]
fig.path(ring, INK, 1.8, close=True)
for k, (x, y) in enumerate(ring):
    fig.circle(x, y, 7, RED if k % 2 else "#ffffff", RED, 1.6)
fig.text(557, 242, "S_8 from above: atoms", 13)
fig.text(557, 258, "alternately up and down", 13)
fig.molecule([("S", 0, 0), ("O", -0.5, 0.87), ("O", 0.5, 0.87), ("<HO", -0.87, -0.5), ("OH", 0.87, -0.5)],
             [(0, 1, 2), (0, 2, 2), (0, 3, 1), (0, 4, 1)], 557, 307, 36)
fig.text(557, 362, "sulfuric acid, +6", 13)
fig.save(__file__)
