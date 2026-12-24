"""Ellingham diagram: standard Gibbs energy of oxidation per mole of O2 against temperature, straight
lines from the enthalpies and entropies at 298 K (Chemistry 2e, m68865), phase changes ignored.
Used by content/inorganic-chemistry/solid-state-chemistry/extraction-of-metals.md"""
import sys
from math import atan2, degrees
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

# label: (reaction enthalpy in kJ/mol, reaction entropy in J/(mol K)), per mole of O2
LINES = [("4 Ag + O_2 → 2 Ag_2O", -62.1, -132.8, -10), ("4 Cu + O_2 → 2 Cu_2O", -337.2, -151.5, -9),
         ("2 Fe + O_2 → 2 FeO", -544.0, -138.3, -9), ("^4/_3 Cr + O_2 → ^2/_3 Cr_2O_3", -759.8, -182.8, -10),
         ("^4/_3 Al + O_2 → ^2/_3 Al_2O_3", -1117.3, -209.0, -10), ("2 Ca + O_2 → 2 CaO", -1269.8, -212.2, -10)]
CO = (-221.0, 178.7)

fig = Svg(660, 500)
X = lambda t: 74 + (t - 250) * 0.243
Y = lambda g: 50 + (100 - g) * 0.303
G = lambda h, s, t: h - t * s / 1000
fig.text(74, 24, "standard Gibbs energy of oxidation, kJ per mole of O_2", 14, anchor="start")
fig.line(74, Y(110), 74, Y(-1250))
fig.line(74, Y(-1250), 648, Y(-1250))
for g in range(0, -1201, -200):
    fig.line(70, Y(g), 74, Y(g), width=1.2)
    fig.text(66, Y(g) + 4.5, str(g).replace("-", "−"), 13, anchor="end")
for t in (500, 1000, 1500, 2000, 2500):
    fig.line(X(t), Y(-1250), X(t), Y(-1250) + 4, width=1.2)
    fig.text(X(t), Y(-1250) + 18, str(t), 13)
fig.text(361, 494, "temperature / K", 13)
fig.line(74, Y(0), 648, Y(0), width=1, dash="2 4")
fig.text(X(2150), Y(0) - 8, "above zero: the oxide decomposes", 13, anchor="end")

for lab, h, s, dy in LINES:
    t2 = min(2600, (100 - h) / -s * 1000)
    fig.line(X(298), Y(G(h, s, 298)), X(t2), Y(G(h, s, t2)), INK, 2)
    ang = -degrees(atan2(Y(G(h, s, 300)) - Y(G(h, s, 1300)), X(1300) - X(300)))
    x0, y0 = X(330), Y(G(h, s, 330)) + dy
    fig.raw(f'<g transform="rotate({ang:.1f} {x0:.0f} {y0:.0f})">')
    fig.text(x0, y0, lab, 13, anchor="start")
    fig.raw("</g>")
fig.line(X(298), Y(G(*CO, 298)), X(2600), Y(G(*CO, 2600)), RED, 2.6, "8 5")
fig.text(X(1940), Y(-510), "2 C + O_2 → 2 CO", 13, RED, "start", weight="bold")
for h, s, dx, dy, lab in ((-544.0, -138.3, 6, 24, "1019 K"), (-759.8, -182.8, 8, 28, "1490 K"),
                          (-1117.3, -209.0, 8, 33, "2312 K")):
    t = (h - CO[0]) / (s - CO[1]) * 1000
    fig.circle(X(t), Y(G(h, s, t)), 5, fill="none", stroke=BLUE, width=2)
    fig.text(X(t) - dx, Y(G(h, s, t)) + dy, lab, 13, BLUE, "end")
fig.save(__file__)
