"""Left: life cycle of a homosporous fern on a circle. Right: relationships of living vascular plants.

Used by content/botany/plant-reproduction-and-diversity/ferns-and-lycophytes.md
"""
import sys
from math import cos, sin, radians, pi
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 400)
CX, CY, R = 205, 215, 112
pt = lambda a, r=R: (CX + r * cos(radians(a)), CY + r * sin(radians(a)))
fig.text(CX, 24, "Life cycle of a typical fern", 15, weight="bold")
fig.line(20, CY, CX * 2 - 20, CY, width=1.2, dash="4 4")
# diploid upper half (double line), haploid lower half (single); time runs clockwise
for r in (R - 3, R + 3):
    fig.path([pt(180 + 180 * k / 60, r) for k in range(61)], BLUE, 2)
fig.path([pt(180 * k / 60) for k in range(61)], RED, 2)
for a, c in ((225, BLUE), (315, BLUE), (45, RED), (135, RED)):
    x, y = pt(a)
    fig._head(x, y, radians(a) + pi / 2, c, 13)
fig.text(CX, CY - 34, "Diploid, 2n", 14, BLUE, weight="bold")
fig.text(CX, CY - 16, "the fern we see", 13)
fig.text(CX, CY + 26, "Haploid, n", 14, RED, weight="bold")
fig.text(CX, CY + 44, "millimetres across", 13)
def stage(a, lines, dx, dy, anchor):
    x, y = pt(a)
    fig.circle(x, y, 5, BLUE if a > 180 else RED, INK, 1)
    for k, s in enumerate(lines):
        fig.text(x + dx, y + dy + 16 * k, s, 13, anchor=anchor)
stage(270, ["sporophyte: roots, stem, fronds"], 0, -16, "middle")
stage(90, ["prothallus: eggs", "and swimming sperm"], 0, 24, "middle")
stage(205, ["young", "sporophyte"], -12, -14, "end")
stage(335, ["sporangia", "in sori"], 12, -14, "start")
stage(25, ["spores", "in the wind"], 12, 8, "start")
fig.text(CX + R + 10, CY - 6, "MEIOSIS", 13, INK, "start", "bold")
fig.text(CX - R + 12, CY + 5, "FERTILISATION", 13, INK, "start", "bold", box=True)

# tree
fig.text(530, 24, "Living vascular plants", 15, weight="bold")
TX, tips = 520, [("Lycophytes", 80, "microphylls"), ("Horsetails", 150, ""), ("Ferns", 210, "with whisk ferns"), ("Seed plants", 290, "")]
hf = (150 + 210) / 2; hs = (hf + 290) / 2; hr = (80 + hs) / 2
fig.line(418, hr, 436, hr, width=2)
fig.line(436, 80, 436, hs, width=2); fig.line(436, 80, TX, 80, width=2)
fig.line(436, hs, 462, hs, width=2)
fig.line(462, hf, 462, 290, width=2); fig.line(462, 290, TX, 290, width=2)
fig.line(462, hf, 490, hf, width=2)
fig.line(490, 150, 490, 210, width=2); fig.line(490, 150, TX, 150, width=2); fig.line(490, 210, TX, 210, width=2)
for n, y, sub in tips:
    fig.text(TX + 7, y + 4.5, n, 14, anchor="start", weight="bold")
    if sub:
        fig.text(TX + 7, y + 21, sub, 13, anchor="start")
fig.line(TX + 126, 142, TX + 126, 236, width=1.2)
fig.line(TX + 120, 142, TX + 126, 142, width=1.2); fig.line(TX + 120, 236, TX + 126, 236, width=1.2)
fig.text(TX + 124, 130, "ferns, broad sense", 13, anchor="end")
fig.text(540, 340, "Only the last branch bears seeds;", 13)
fig.text(540, 357, "the others spread by spores.", 13)
fig.save(__file__)
