"""Tree of the deuterostomes with the five living classes of echinoderms, their approximate numbers of
living species (Wikipedia, Echinoderm) and changes marked on branches. Branch lengths carry no time.
Used by content/zoology/animal-diversity/echinoderms.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 350, 13)
rows = [("Chordates", "vertebrates, tunicates, lancelets", None), ("Hemichordates", "acorn worms, pterobranchs", None),
        ("Crinoids", "sea lilies, feather stars", 580), ("Asteroids", "sea stars", 1900),
        ("Ophiuroids", "brittle stars", 2300), ("Echinoids", "sea urchins, sand dollars", 900),
        ("Holothuroids", "sea cucumbers", 1430)]
y = [62 + 40 * i for i in range(7)]
TIP = 345
fig.text(TIP + 8, 28, "group", anchor="start", weight="bold")
fig.text(648, 28, "species", anchor="end", weight="bold")
for (a, b, n), yy in zip(rows, y):
    fig.text(TIP + 8, yy - 1, a, anchor="start", weight="bold")
    fig.text(TIP + 8, yy + 14, b, anchor="start")
    if n:
        fig.text(648, yy + 4, "about %d" % n, anchor="end")
ast, ech = (y[3] + y[4]) / 2, (y[5] + y[6]) / 2
ele = (ast + ech) / 2
ec = (y[2] + ele) / 2
amb = (y[1] + ec) / 2
root = (y[0] + amb) / 2


def node(x, ya, yb):
    fig.line(x, ya, x, yb, INK, 2)


H = lambda x1, yy, x2: fig.line(x1, yy, x2, yy, INK, 2)
H(20, root, 45); node(45, y[0], amb); H(45, y[0], TIP)
H(45, amb, 105); node(105, y[1], ec); H(105, y[1], TIP)
H(105, ec, 205); node(205, y[2], ele); H(205, y[2], TIP)
H(205, ele, 255); node(255, ast, ech)
for yy, a, b in ((ast, y[3], y[4]), (ech, y[5], y[6])):
    H(255, yy, 300); node(300, a, b); H(300, a, TIP); H(300, b, TIP)
fig.rect(28, root - 6, 9, 12, fill=BLUE, stroke=BLUE)
fig.rect(128, ec - 6, 9, 12, fill=RED, stroke=RED)
fig.circle(170, ec, 6, fill="#fbf8f2", stroke=RED, width=2.2)
fig.text(97, amb + 17, "A", weight="bold", anchor="end")
fig.rect(22, 262, 9, 12, fill=BLUE, stroke=BLUE)
fig.text(38, 273, "gill slits (probably)", anchor="start")
fig.rect(22, 284, 9, 12, fill=RED, stroke=RED)
fig.text(38, 295, "stereom, five-part adult", anchor="start")
fig.circle(27, 312, 6, fill="#fbf8f2", stroke=RED, width=2.2)
fig.text(38, 317, "gill slits lost", anchor="start")
fig.text(22, 339, "A = Ambulacraria", anchor="start")
fig.save(__file__)
