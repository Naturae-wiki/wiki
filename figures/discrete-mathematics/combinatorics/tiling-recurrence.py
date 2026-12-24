"""The five tilings of a 2 by 3 board with dominoes and 2 by 2 squares, sorted by how the right end is covered.
Used by discrete-mathematics/combinatorics/recurrence-relations."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE


def tilings(n):
    """Tilings of a 2 by n board as strings: V upright domino, H two flat dominoes, S square."""
    if n < 0:
        return []
    if n == 0:
        return [""]
    return [t + "V" for t in tilings(n - 1)] + [t + "H" for t in tilings(n - 2)] + [t + "S" for t in tilings(n - 2)]


d = Diagram(700, 200)
C = 32
xs = [30, 160, 290, 440, 580]
for x0, t in zip(xs, tilings(3)):
    x = x0
    for i, p in enumerate(t):
        last = i == len(t) - 1
        fill = PALE["ochre"] if last else "#ffffff"
        if p == "V":
            d.box(x, 60, C, 2 * C, fill=fill, lw=2); x += C
        elif p == "H":
            d.box(x, 60, 2 * C, C, fill=fill, lw=2); d.box(x, 60 + C, 2 * C, C, fill=fill, lw=2); x += 2 * C
        else:
            d.box(x, 60, 2 * C, 2 * C, fill=fill, lw=2); x += 2 * C
for a, b, top, low in ((30, 386, "last piece: upright domino", "a(2) = 3 ways to fill the rest"),
                       (440, 536, "two flat dominoes", "a(1) = 1 way"), (580, 676, "a square", "a(1) = 1 way")):
    d.line([(a, 142), (a, 150), (b, 150), (b, 142)], color=GREY)
    d.text((a + b) / 2, 34, top)
    d.text((a + b) / 2, 170, low)
d.save(__file__)
