"""Six life cycles unrolled from one fertilisation to the next: diploid phase left, haploid phase right.

Box height is a rough rank of body size (0 = single cells only, 3 = the main body), not a measurement.
Used by content/botany/plant-reproduction-and-diversity/alternation-of-generations.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

ROWS = [  # organism, group, diploid (rank, text), haploid (rank, text)
    ("Chara", "green alga", (0, "zygote only"), (3, "whole body")),
    ("Ulva", "green alga", (3, "sheet"), (3, "sheet, same form")),
    ("Moss", "land plant", (2, "stalk and capsule"), (3, "leafy shoot")),
    ("Fern", "land plant", (3, "leafy plant"), (1, "prothallus, mm")),
    ("Flowering plant", "land plant", (3, "whole visible plant"), (0.6, "a few cells")),
    ("Human", "animal", (3, "whole body"), (0, "gametes only")),
]
HEIGHT = {0: 0, 0.6: 18, 1: 22, 2: 26, 3: 38}
X0, XM, X1, TOP, STEP = 180, 412, 644, 92, 54

fig = Svg(660, 432)
fig.text((X0 + XM) / 2, 24, "Diploid phase (2n)", 15, BLUE, weight="bold")
fig.text((XM + X1) / 2, 24, "Haploid phase (n)", 15, RED, weight="bold")
for x, s, a in ((X0, "fertilisation", "middle"), (XM, "meiosis", "middle"), (X1 + 4, "fertilisation", "end")):
    fig.text(x, 48, s, 13, anchor=a)
    fig.line(x if x < X1 else X1, 54, x if x < X1 else X1, TOP + 5 * STEP + 26, width=1.2, dash="4 4")
for i, (name, group, dip, hap) in enumerate(ROWS):
    y = TOP + i * STEP
    fig.text(14, y - 1, name, 14, weight="bold", anchor="start", italic=name in ("Chara", "Ulva"))
    fig.text(14, y + 15, group, 13, anchor="start")
    for (rank, label), a, b, col, sets in ((dip, X0, XM, BLUE, 2), (hap, XM, X1, RED, 1)):
        for k in range(sets):
            off = (k - (sets - 1) / 2) * 5
            fig.line(a + 3, y + off, b - 3, y + off, col, 1.8)
        h = HEIGHT[rank]
        if h:
            fig.rect(a + 26, y - h / 2, b - a - 52, h, "#e3ebf0" if sets == 2 else "#f3e1dc", col, 1.6, 5)
            fig.text((a + b) / 2, y + 4.5, label, 13)
        else:
            fig.text((a + b) / 2, y + 4.5, label, 13, box=True)
fig.text(14, 406, "Double line: two chromosome sets. Single line: one set.", 13, anchor="start")
fig.text(14, 424, "Box: body built by mitosis; its height is a rough rank of size, not a scale.", 13, anchor="start")
fig.save(__file__)
