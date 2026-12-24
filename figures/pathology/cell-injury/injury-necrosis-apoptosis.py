"""Reversible cell injury, necrosis and apoptosis: the changes in shape, side by side.

Schematic; sizes are relative within the figure only.

Used by content/pathology/cell-injury/cell-injury-and-death.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/cell-injury/injury-necrosis-apoptosis.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 470
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="middle"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def circle(x, y, r, fill="white", c=INK, w=1.5, extra=""):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    """Straight arrow with a filled head drawn as its own path."""
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)

PALE = "#f3ead9"


def mito(x, y, r=7, burst=False):
    path(f"M{x - 2 * r} {y}a{2 * r} {r} 0 1 0 {4 * r} 0a{2 * r} {r} 0 1 0 {-4 * r} 0", GREEN, 1.5, "white",
         ' stroke-dasharray="4 3"' if burst else "")
    path(f"M{x - r} {y - r + 2}v{r}M{x} {y + r - 2}v{-r}M{x + r} {y - r + 2}v{r}", GREEN, 1.2)


# normal cell
circle(90, 130, 48, PALE, INK, 2.5)
circle(90, 122, 17, "#c9d8e4", BLUE)
mito(76, 156, 6)
mito(112, 154, 6)
title(90, 28, "Healthy or adapted")
text(90, 200, "pumps keep", "middle")
text(90, 215, "volume constant", "middle")
# reversible injury: larger cell with blebs, swollen mitochondria, whole membrane
path("M255 80C290 52 345 60 362 92C378 96 384 112 372 124C384 160 360 196 322 196C314 208 292 206 288 194"
     "C250 190 228 160 236 124C222 116 226 92 246 92C248 86 250 83 255 80Z", INK, 2.5, PALE)
circle(303, 118, 19, "#c9d8e4", BLUE)
mito(272, 158, 9)
mito(334, 160, 9)
title(303, 28, "Reversible injury")
text(303, 228, "cell and organelles swell,", "middle")
text(303, 243, "blebs; membrane still whole", "middle")
# necrosis: broken membrane, contents escaping, faded nucleus
path("M520 84C545 58 600 58 624 84M642 112C652 140 644 168 622 186M592 200C566 206 538 198 522 182M504 156C498 136 500 116 508 104",
     RED, 2.5)
circle(574, 122, 18, "#e8eef3", BLUE, 1.2, ' stroke-dasharray="2 3"')
mito(546, 162, 9, True)
mito(604, 162, 9, True)
for x1, y1, x2, y2 in ((632, 98, 660, 82), (608, 192, 630, 212), (514, 170, 490, 188), (512, 94, 492, 76)):
    arrow(x1, y1, x2, y2, RED)
title(574, 28, "Necrosis", )
text(574, 228, "membrane broken, contents", "middle")
text(574, 243, "leak out: inflammation", "middle")
# arrows of the upper row
arrow(146, 118, 222, 118)
text(184, 106, "injury", "middle")
arrow(222, 146, 146, 146, GREEN)
text(184, 164, "recovery", "middle", GREEN)
arrow(388, 132, 486, 132, RED)
path("M434 50V112M434 146V210", INK, 1.5, "none", ' stroke-dasharray="6 4"')
text(434, 46, "point of no return", "middle", INK, ' font-size="11"')
# apoptosis row
path("M90 224V368H180", BLUE, 1.8)
arrow(180, 368, 206, 368, BLUE)
text(102, 300, "signal to die,", "start", BLUE)
text(102, 315, "ATP available", "start", BLUE)
circle(250, 368, 32, "#e2cfae", INK, 2.5)
path("M236 356a10 9 0 1 0 14 12M256 352a9 8 0 1 0 12 12", BLUE, 5)
arrow(292, 368, 340, 368, BLUE)
for x, y, r, n in ((378, 350, 17, 1), (412, 372, 14, 0), (380, 392, 13, 1)):
    circle(x, y, r, "#e2cfae", INK, 2.5)
    if n:
        circle(x, y, 5, BLUE, BLUE)
arrow(436, 368, 490, 368, BLUE)
path("M508 340C530 318 610 320 630 346C650 378 620 412 576 412C530 414 500 384 508 340Z", OCHRE, 2.5, "white")
circle(606, 382, 15, "#c9d8e4", OCHRE)
for x, y in ((545, 356), (578, 350), (552, 386)):
    circle(x, y, 11, "#e2cfae", INK, 1.8)
title(434, 300, "Apoptosis")
text(250, 428, "shrinks, chromatin", "middle")
text(250, 443, "condenses", "middle")
text(394, 428, "bodies wrapped", "middle")
text(394, 443, "in membrane", "middle")
text(574, 434, "eaten by a phagocyte:", "middle")
text(574, 449, "little or no inflammation", "middle")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
