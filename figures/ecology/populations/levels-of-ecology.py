"""Four levels of ecological study, each adding something to the one above, with a typical question
and quantity. Used by ecology/populations/scope-of-ecology."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

H, TOP = 112, 34
fig = Svg(660, TOP + 4 * H + 6)
fig.text(110, 20, "What is included", weight="bold")
fig.text(236, 20, "A question", anchor="start", weight="bold")
fig.text(484, 20, "A measured quantity", anchor="start", weight="bold", size=14)

SAME = [(80, 50), (108, 68), (136, 48), (88, 84), (140, 82)]
OTHER = [(58, 68, "t"), (112, 42, "t"), (118, 90, "s"), (162, 64, "s"), (62, 94, "s"), (164, 92, "t")]


def shapes(y, same, other=(), dx=0):
    for x, v in same:
        fig.circle(x + dx, y + v, 6, fill=BLUE, stroke=BLUE)
    for x, v, k in other:
        x, v = x + dx, y + v
        if k == "t":
            fig.path([(x, v - 7), (x + 7, v + 6), (x - 7, v + 6)], GREEN, fill=GREEN, close=True)
        else:
            fig.rect(x - 5.5, v - 5.5, 11, 11, fill=OCHRE, stroke=OCHRE)


ROWS = [("Organism", ["In what conditions can", "one individual survive,", "grow and reproduce?"], ["body temperature (°C),", "food eaten per day"]),
        ("Population", ["How many are there, and", "is the number rising", "or falling?"], ["density (individuals/ha),", "births per year"]),
        ("Community", ["Which species live", "together, and how do", "they affect one another?"], ["number of species,", "share of each species"]),
        ("Ecosystem", ["How do energy and", "matter move through the", "living and non-living parts?"], ["carbon fixed", "(g/m² per year)"])]
for i, (name, q, m) in enumerate(ROWS):
    y = TOP + i * H
    fig.rect(8, y, 644, H - 6, stroke="#b9b0a4", width=1.2, rx=6)
    fig.text(18, y + 19, name, anchor="start", weight="bold")
    for j, s in enumerate(q):
        fig.text(236, y + 38 + 19 * j, s, anchor="start", size=14)
    for j, s in enumerate(m):
        fig.text(484, y + 47 + 19 * j, s, anchor="start", size=13.5)
y = TOP
shapes(y, [(110, 60)])
shapes(y + H, SAME)
shapes(y + 2 * H, SAME, OTHER)
y += 3 * H
shapes(y - 8, [(96, 62), (128, 74)], [(112, 50, "t"), (142, 56, "t"), (108, 84, "s")])
fig.arrow(30, y + 58, 80, y + 58, OCHRE)
fig.text(50, y + 48, "light", size=13)
fig.arrow(158, y + 58, 212, y + 58, RED)
fig.text(186, y + 48, "heat", size=13)
fig.path([(152, y + 72), (152, y + 94), (76, y + 94), (76, y + 82)], BLUE, 1.6)
fig._head(76, y + 74, -1.5708, BLUE)
fig.text(158, y + 98, "minerals", size=13, anchor="start")
fig.text(70, y + 98, "water", size=13, anchor="end")
fig.save(__file__)
