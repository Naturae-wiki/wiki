"""Tree of living amniotes with the species counts of the text, and two ways of drawing the group Reptilia.

Used by content/zoology/animal-diversity/reptiles.md
"""
import sys
from math import cos, pi, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

COUNT = {"Lizards and snakes": 9193, "Tuatara": 1, "Turtles": 327, "Crocodilians": 25}
total = sum(COUNT.values())
fig = Svg(660, 326, font=14)
Y = {k: v - 40 for k, v in {"Mammals": 70, "Lizards and snakes": 122, "Tuatara": 174, "Turtles": 226,
                           "Crocodilians": 278, "Birds": 330}.items()}
TIP = 300
# the traditional class: shaded, stops above the birds
fig.rect(312, 58, 236, 204, fill="#E9DFC9", stroke="none", rx=8)


def join(x, a, b, xa=TIP, xb=TIP):
    """Vertical bar at x joining two branches at heights a and b; returns the height of the stem."""
    fig.line(x, a, x, b, width=2.2)
    fig.line(x, a, xa, a, width=2.2)
    fig.line(x, b, xb, b, width=2.2)
    return (a + b) / 2


lep = join(220, Y["Lizards and snakes"], Y["Tuatara"])
arc = join(240, Y["Crocodilians"], Y["Birds"])
ta = join(175, Y["Turtles"], arc, TIP, 240)
rep = join(110, lep, ta, 220, 175)
root = join(45, Y["Mammals"], rep, TIP, 110)
fig.line(22, root, 45, root, width=2.2)
for x, y, s in ((45, root, "A"), (110, rep, "R"), (175, ta, "T"), (240, arc, "C")):
    fig.circle(x, y, 10, fill="#ffffff")
    fig.text(x, y + 5, s, 13, weight="bold")
for name, y in Y.items():
    fig.text(322, y - 2 if name in COUNT else y + 5, name, 15, anchor="start", weight="bold")
    if name in COUNT:
        n = COUNT[name]
        share = 100 * n / total
        fig.text(322, y + 16, f"{n} species"
                 + (f" ({share:.1f}%)" if share > 0.05 else ""), 13, anchor="start")
# brackets on the right
fig.path([(556, 60), (566, 60), (566, 260), (556, 260)], INK, 2, "5 4")
fig.text(574, 150, "traditional", 13, anchor="start")
fig.text(574, 167, "class", 13, anchor="start")
fig.path([(640, 60), (652, 60), (652, 306), (640, 306)], RED, 2.4)
fig.text(634, 295, "clade: all descendants of R", 13, RED, anchor="end")
fig.save(__file__)
