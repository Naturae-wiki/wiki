"""Left: the two orientations of two chromosome pairs in the first meiotic division and the nuclei they give.
Right: gamete frequencies of the double heterozygote AB/ab for recombination fractions r = 1/2 and r = 0.17.

Used by content/genetics/classical-genetics/mendels-law-of-independent-assortment.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

TAN = "#e3c48f"
fig = Svg(660, 350)
fig.text(195, 22, "(a) Two chromosome pairs, two orientations", weight="bold")
fig.text(530, 22, "(b) Gametes of AB/ab", weight="bold")


def chromosome(x, y, length, label, parent):
    """Two chromatids lying across the spindle, with the allele written on both."""
    for k in (0, 1):
        fig.rect(x - length / 2, y + 17 * k, length, 15, fill=TAN if parent == 1 else "#fff", rx=7)
        fig.text(x, y + 17 * k + 12, label, 13, weight="bold")


for cx, name, top, bottom in ((100, "Orientation 1 (1/2)", "AB", "ab"), (290, "Orientation 2 (1/2)", "Ab", "aB")):
    fig.text(cx, 48, name, 13)
    fig.rect(cx - 82, 78, 164, 134, stroke="#8a8178", rx=40)
    fig.line(cx - 82, 145, cx + 82, 145, "#8a8178", 1.2, "4 4")
    for letters, y in ((top, 101), (bottom, 157)):
        for ch, x, length in ((letters[0], cx - 33, 66), (letters[1], cx + 38, 40)):
            chromosome(x, y, length, ch, 1 if ch.isupper() else 2)
    fig.arrow(cx, 98, cx, 60, RED)
    fig.arrow(cx, 192, cx, 230, RED)
    fig.text(cx, 254, "nuclei after both divisions:", 13)
    fig.text(cx, 278, f"2 {top}  +  2 {bottom}", 16, weight="bold")
fig.text(195, 312, "All cells together: 1/4 each of AB, ab, Ab, aB", 14)
fig.rect(48, 326, 24, 12, fill=TAN, rx=6)
fig.text(78, 337, "from one parent", 13, anchor="start")
fig.rect(206, 326, 24, 12, fill="#fff", rx=6)
fig.text(236, 337, "from the other parent", 13, anchor="start")

# (b) gamete frequencies
base, scale = 270, 400
fig.line(438, base, 650, base)
fig.line(438, base, 438, base - 0.5 * scale)
for t in (0, 0.25, 0.5):
    fig.line(433, base - t * scale, 438, base - t * scale)
    fig.text(430, base - t * scale + 5, f"{t:g}", 13, anchor="end")
for i, g in enumerate(("AB", "ab", "Ab", "aB")):
    x = 446 + 52 * i
    for k, r in enumerate((0.5, 0.17)):
        f = (1 - r) / 2 if g in ("AB", "ab") else r / 2
        fig.rect(x + 21 * k, base - f * scale, 21, f * scale, fill="#fff" if k == 0 else BLUE, stroke=BLUE)
    fig.text(x + 21, base + 18, g, 14, weight="bold")
fig.text(493, base + 36, "parental", 13)
fig.text(597, base + 36, "recombinant", 13)
fig.rect(556, 62, 14, 12, fill="#fff", stroke=BLUE)
fig.text(576, 73, "r = 1/2", 13, anchor="start")
fig.rect(556, 84, 14, 12, fill=BLUE, stroke=BLUE)
fig.text(576, 95, "r = 0.17", 13, anchor="start")
fig.text(545, 337, "r: recombinant fraction", 13)
fig.save(__file__)
