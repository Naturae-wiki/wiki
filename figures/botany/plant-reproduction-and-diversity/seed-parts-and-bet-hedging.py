"""Left: parts of a bean seed (one cotyledon removed) and of a maize grain, schematic. Right: long-run
growth rate of an annual against the fraction of seeds that germinates (Y = 10, s = 0.9, p = 0.5).
Used by botany/plant-reproduction-and-diversity/seeds-and-germination."""
import sys
from math import cos, exp, log, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

Y0, S, P = 10, 0.9, 0.5


def growth(g):
    return exp(P * log(g * Y0 + (1 - g) * S) + (1 - P) * log((1 - g) * S))


def oval(cx, cy, a, b):
    return [(cx + a * cos(2 * pi * k / 40), cy + b * sin(2 * pi * k / 40)) for k in range(40)]


fig = Svg(660, 390, font=13)
fig.text(90, 24, "Bean (eudicot)", 14, weight="bold")
fig.path(oval(80, 110, 52, 70), INK, 4, fill="#f3e3c0", close=True)
fig.path([(52, 78), (62, 92), (68, 112), (62, 132)], GREEN, 7)
fig.path([(52, 78), (62, 66), (74, 62)], GREEN, 4)
fig.path([(62, 132), (54, 146)], RED, 7)
for y, x, s in ((62, 76, "plumule"), (90, 112, "cotyledon"), (118, 70, "hypocotyl"), (146, 58, "radicle"), (172, 100, "seed coat")):
    fig.line(x, y, 146, y, width=1)
    fig.text(150, y + 4, s, anchor="start")
fig.text(100, 214, "Maize grain (monocot)", 14, weight="bold")
fig.path([(40, 236), (120, 236), (130, 262), (98, 356), (62, 356), (30, 262)], INK, 4, fill="#f3e3c0", close=True)
fig.path([(58, 280), (84, 290), (88, 330), (76, 348), (64, 344)], OCHRE, 2, fill="#e2c07a", close=True)
fig.path([(66, 296), (69, 318)], GREEN, 6)
fig.path([(69, 320), (70, 338)], RED, 6)
for y, x, s in ((254, 108, "endosperm"), (282, 121, "coat + fruit wall"), (302, 82, "scutellum"), (316, 70, "shoot"), (336, 71, "radicle")):
    fig.line(x, y, 146, y, width=1)
    fig.text(150, y + 4, s, anchor="start")

X = lambda g: 350 + g * 280
Y = lambda r: 325 - r / 2 * 255
fig.text(490, 24, "How many seeds should wait?", 14, weight="bold")
fig.line(350, 325, 630, 325)
fig.line(350, 325, 350, 70)
for k in range(6):
    fig.line(X(k / 5), 325, X(k / 5), 330)
    fig.text(X(k / 5), 346, f"{k / 5:.1f}")
for r in (0, 0.5, 1, 1.5, 2):
    fig.line(345, Y(r), 350, Y(r))
    fig.text(341, Y(r) + 4, f"{r:.1f}", anchor="end")
fig.text(490, 372, "fraction germinating each year")
fig.text(352, 56, "mean yearly growth factor", anchor="start")
fig.line(350, Y(1), 630, Y(1), width=1.2, dash="5 4")
fig.text(472, Y(1) + 18, "below this line the population shrinks")
fig.path([(X(k / 80), Y(growth(k / 80))) for k in range(80)] + [(X(1), Y(0))], BLUE, 2.4)
g = P - (1 - P) * S / (Y0 - S)
fig.circle(X(g), Y(growth(g)), 4, fill=BLUE, stroke=BLUE)
fig.text(X(g), Y(growth(g)) - 12, f"best: {g:.2f}, factor {growth(g):.2f}")
fig.save(__file__)
print(g, [(q, growth(q)) for q in (0, .45, .9, .99)])
