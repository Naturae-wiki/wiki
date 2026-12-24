"""The five largest mass extinctions of the Phanerozoic on a time axis: share of genera lost (bars)
and range of published estimates of species lost (vertical marks).

Values as given in Wikipedia "Extinction event" and Biology 2e "The Biodiversity Crisis".
Used by content/evolutionary-biology/history-of-life/mass-extinctions.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

# name, start and end (Ma), genera lost %, species lost % (low, high)
EVENTS = [("End-Ordovician", 445, 444, 57, 85, 85), ("Late Devonian", 372, 359, 50, 70, 75),
          ("End-Permian", 252, 252, 84, 81, 96), ("End-Triassic", 201, 201, 48, 70, 80),
          ("End-Cretaceous", 66, 66, 50, 75, 75)]
PERIODS = [("Cm", 539), ("O", 487), ("S", 443), ("D", 420), ("C", 359), ("P", 299), ("T", 252),
           ("J", 201), ("K", 143), ("Pg", 66), ("N", 23)]

fig = Svg(660, 390)
x = lambda ma: 640 - ma * 580 / 545
y = lambda pc: 300 - pc * 2.3
for pc in range(0, 101, 25):
    fig.line(x(545), y(pc), 640, y(pc), "#d5cdbf" if pc else INK, 1)
    fig.text(54, y(pc) + 5, str(pc), 13, anchor="end")
fig.text(12, 20, "loss (%)", 13, anchor="start")
fig.rect(200, 9, 14, 13, fill=BLUE, stroke=BLUE)
fig.text(220, 20, "genera", 13, anchor="start")
fig.line(300, 9, 300, 22, RED, 3)
fig.circle(300, 15.5, 4, fill=RED, stroke=RED)
fig.text(310, 20, "species (range of estimates)", 13, anchor="start")
for name, a, b, g, lo, hi in EVENTS:
    m = x((a + b) / 2)
    w = max(12, x(b) - x(a))
    fig.rect(m - w / 2, y(g), w, y(0) - y(g), fill=BLUE, stroke=BLUE)
    s = m + w / 2 + 9
    fig.line(s, y(lo), s, y(hi), RED, 3)
    for v in {lo, hi}:
        fig.circle(s, y(v), 4, fill=RED, stroke=RED)
    fig.text(m + (42 if name == "End-Triassic" else 5), y(hi) - 12, name, 13, weight="bold", box=True)
    fig.text(m - w / 2 - 5, y(g) + 14, str(g), 13, BLUE, "end", box=True)
ends = [p[1] for p in PERIODS[1:]] + [0]
for (n, a), b in zip(PERIODS, ends):
    fig.rect(x(a), 300, x(b) - x(a), 22, width=1)
    fig.text((x(a) + x(b)) / 2, 316, n, 13)
for ma in range(0, 501, 100):
    fig.line(x(ma), 322, x(ma), 330, INK, 1.2)
    fig.text(x(ma), 345, str(ma), 13)
fig.text(350, 370, "age (Ma)", 13)
fig.save(__file__)
