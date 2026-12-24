"""Thirty-two rows of the elementary cellular automata 90 and 110 from one black cell.
Used by theory-of-computation/automata-and-languages/cellular-automata."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY

T, S = 32, 6


def history(rule, width, start):
    row = [0] * width
    row[start] = 1
    for _ in range(T):
        yield row
        p = [0] + row + [0]
        row = [rule >> (4 * p[i] + 2 * p[i + 1] + p[i + 2]) & 1 for i in range(width)]


d = Diagram(680, 262)
for rule, width, start, x0 in [(90, 65, 32, 20), (110, 36, 33, 440)]:
    rows = list(history(rule, width, start))
    if rule == 90:
        assert sum(map(sum, rows)) == 243
    path = ""
    for t, row in enumerate(rows):
        i = 0
        while i < width:
            j = i
            while j < width and row[j]:
                j += 1
            if j > i:
                path += f"M{x0 + i * S} {40 + t * S}h{(j - i) * S}v{S}h-{(j - i) * S}z"
            i = j + 1
    d.shapes.append(f'<path d="{path}" fill="{INK}"/>')
    d.box(x0, 40, width * S, T * S, stroke=GREY, lw=1)
    d.text(x0 + width * S / 2, 20, f"Rule {rule}", bold=True)
d.text(20, 248, "each row is one step; time runs downwards", size=13, anchor="start")
d.save(__file__)
