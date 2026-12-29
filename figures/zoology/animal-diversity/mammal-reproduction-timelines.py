"""Time inside the mother, in the egg and on milk for one monotreme, one marsupial and one placental mammal.

Used by content/zoology/animal-diversity/mammals.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

# days inside the mother, in the laid egg, on milk (midpoints of the published ranges)
DATA = [("Monotreme", "platypus", 28, 10, 122), ("Marsupial", "tammar wallaby", 26.5, 0, 325),
        ("Placental", "house mouse", 20, 0, 22)]
fig = Svg(660, 312, font=14)
X0, S = 252, 1.09                              # start of the bars, pixels per day
Y = [84, 158, 232]
IN, EGG, MILK = "#A9553F", "#ffffff", "#C9D9E4"
# tree at the left
fig.line(12, (Y[0] + (Y[1] + Y[2]) / 2) / 2, 28, (Y[0] + (Y[1] + Y[2]) / 2) / 2, width=2.2)
fig.line(28, Y[0], 28, (Y[1] + Y[2]) / 2, width=2.2)
fig.line(28, Y[0], 120, Y[0], width=2.2)
fig.line(28, (Y[1] + Y[2]) / 2, 74, (Y[1] + Y[2]) / 2, width=2.2)
fig.line(74, Y[1], 74, Y[2], width=2.2)
for y in Y[1:]:
    fig.line(74, y, 120, y, width=2.2)
for d in range(0, 361, 60):
    fig.line(X0 + d * S, 50, X0 + d * S, 266, "#ddd5c7", 1)
    fig.text(X0 + d * S, 284, str(d), 13)
fig.text(X0 + 180 * S, 304, "days since the start of pregnancy", 14)
for (group, name, inside, egg, milk), y in zip(DATA, Y):
    fig.text(128, y - 2, group, 14, anchor="start", weight="bold")
    fig.text(128, y + 15, name, 13, anchor="start")
    x = X0
    for d, c in ((inside, IN), (egg, EGG), (milk, MILK)):
        if d:
            fig.rect(x, y - 14, d * S, 28, fill=c, width=1.4)
            x += d * S
    fig.text(x + 8, y + 5, f"{100 * inside / (inside + egg + milk):.0f}% inside", 14, anchor="start", box=True) if x < 520 else \
        fig.text(x - 8, y + 5, f"{100 * inside / (inside + egg + milk):.0f}% inside", 14, anchor="end")
for x, c, s in ((252, IN, "inside mother"), (392, EGG, "laid egg"), (498, MILK, "on milk")):
    fig.rect(x, 14, 18, 16, fill=c, width=1.4)
    fig.text(x + 25, 27, s, 14, anchor="start")
fig.save(__file__)
