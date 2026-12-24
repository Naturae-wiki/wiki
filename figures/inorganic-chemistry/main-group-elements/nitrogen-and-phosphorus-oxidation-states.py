"""Left: Gibbs energy per atom of the oxidation states of nitrogen and phosphorus in acid (Frost diagram), 25 °C.
Right: structures of nitric, phosphoric and phosphorous acid.

Energies from Gibbs energies of formation (Chemistry 2e m68865), with HNO2 from the potential of NO3-/HNO2 (m68870)
and aqueous H3PO4 from H2PO4- and its acid constant (m68866).
Used by inorganic-chemistry/main-group-elements/nitrogen-group.
"""
import sys
from math import log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

W, F, RT = -237.1, 96.485, 8.314462618e-3 * 298.15
NO3 = -108.7 - 3 * W
N = [(-3, -79.31, "NH_4^+"), (0, 0, "N_2"), (1, (103.7 - W) / 2, "N_2O"), (2, 87.6 - W, "NO"),
     (3, NO3 - 2 * F * 0.92, "HNO_2"), (4, 51.3 - 2 * W, "NO_2"), (5, NO3, "NO_3^−")]
P = [(-3, 13.5, "PH_3"), (0, 0, "P_4"), (5, -1130.4 + RT * log(7.5e-3) - 4 * W, "H_3PO_4")]

fig = Svg(660, 400)
X = lambda n: 95 + 41 * (n + 3)
Y = lambda g: 268 - 0.355 * g
fig.text(35, 24, "Gibbs energy per atom / (kJ/mol)", 14, weight="bold", anchor="start")
fig.line(65, Y(660), 65, Y(-228))
for g in (-200, 0, 200, 400, 600):
    fig.line(60, Y(g), 65, Y(g))
    fig.text(56, Y(g) + 5, str(g).replace("-", "−"), 13, anchor="end")
fig.line(65, Y(0), 445, Y(0), "#c9c0b3", 1)
fig.line(65, Y(-228), 445, Y(-228))
for n in range(-3, 6):
    fig.line(X(n), Y(-228), X(n), Y(-228) + 5)
    fig.text(X(n), Y(-228) + 20, f"{n:+d}".replace("-", "−") if n else "0", 13)
for data, c, dash in ((N, RED, None), (P, BLUE, "7 4")):
    fig.path([(X(n), Y(g)) for n, g, _ in data], c, 2, dash)
    for n, g, name in data:
        fig.circle(X(n), Y(g), 4, c, c)
        if c == RED:
            dx, dy, a = {-3: (0, 20, "middle"), 0: (6, 19, "start"), 5: (-2, -12, "middle")}.get(n, (-9, -5, "end"))
        else:
            dx, dy, a = {-3: (0, -10, "middle"), 0: (-6, -10, "end"), 5: (4, -12, "middle")}[n]
        fig.text(X(n) + dx, Y(g) + dy, name, 14, c, a)
fig.text(X(1), Y(470), "nitrogen", 14, RED, italic=True)
fig.text(X(2) + 14, Y(-130), "phosphorus", 14, BLUE, "end", italic=True)
fig.text(255, 394, "oxidation number", 13)

fig.line(462, 20, 462, 380, "#c9c0b3", 1)
o = 0.87
pos = fig.molecule([("N", 0, 0), ("O", -o, 0.5), ("O^−", 0, -1), ("OH", o, 0.5)], [(0, 1, 2), (0, 2, 1), (0, 3, 1)], 560, 66, 38)
fig.text(pos[0][0], pos[0][1] - 10, "+", 13)
fig.text(560, 136, "nitric acid, +5", 13)
fig.molecule([("P", 0, 0), ("O", 0, 1), ("<HO", -1, 0), ("OH", 0, -1), ("OH", 1, 0)],
             [(0, 1, 2), (0, 2, 1), (0, 3, 1), (0, 4, 1)], 560, 194, 36)
fig.text(560, 260, "phosphoric acid, +5", 13)
fig.molecule([("P", 0, 0), ("O", 0, 1), ("<HO", -1, 0), ("H", 0, -1), ("OH", 1, 0)],
             [(0, 1, 2), (0, 2, 1), (0, 3, 1), (0, 4, 1)], 560, 318, 36, colors={3: RED})
fig.text(560, 384, "phosphorous acid, +3", 13)
fig.save(__file__)
