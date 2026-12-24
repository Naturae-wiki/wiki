"""Where the mediators of inflammation come from, and the branches of arachidonic acid.

Used by content/pathology/inflammation-and-repair/inflammatory-mediators.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/inflammation-and-repair/mediator-sources.py
"""
from math import atan2, cos, sin
from pathlib import Path

W, H = 690, 520
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="middle", c=INK):
    text(x, y, s, anchor, c, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8, extra=""):
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w, "none", extra)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def box(x, y, w, h, lines, c=INK, fill="white", dash=False):
    """Rounded box with centred lines of text."""
    d = ' stroke-dasharray="5 3"' if dash else ""
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{c}" stroke-width="1.6"{d}/>')
    y0 = y + h // 2 + 4 - 15 * (len(lines) - 1) // 2
    for i, s in enumerate(lines):
        text(x + w // 2, y0 + 15 * i, s, "middle")


PALE = "#f3ead9"
title(12, 20, "Ready before the injury", "start")
box(12, 30, 200, 42, ["mast cell granules:", "histamine"], RED)
box(12, 82, 200, 42, ["complement in plasma:", "C3a and C5a cut off"], BLUE)
box(12, 134, 200, 42, ["kininogen in plasma:", "bradykinin cut off"], BLUE)
arrow(212, 51, 258, 51, RED)
arrow(212, 103, 258, 103, BLUE)
arrow(212, 155, 258, 155, BLUE)
path("M20 82V72", BLUE, 1.8)
arrow(20, 82, 20, 73, BLUE)
text(266, 48, "vessels widen and leak, itch")
text(266, 63, "within seconds to minutes", "start", RED)
text(266, 100, "C3a, C5a: histamine release;")
text(266, 115, "C5a also calls neutrophils")
text(266, 152, "vessels widen and leak, pain")
text(266, 167, "gone again within minutes", "start", BLUE)
path("M470 16V178", INK, 1, "none", ' stroke-dasharray="3 4"')
title(486, 20, "Made as new protein", "start")
box(486, 30, 190, 58, ["macrophages and others:", "TNF, IL-1, IL-6,", "chemokines"], GREEN)
text(486, 110, "sticky vessel walls,")
text(486, 125, "more leukocytes, fever;")
text(486, 140, "they also switch on COX-2")
text(486, 160, "over hours", "start", GREEN)
path("M12 192H678", INK, 1)
title(12, 214, "Made on demand from the cell membrane", "start")
box(270, 226, 170, 28, ["membrane phospholipid"], INK)
arrow(355, 254, 355, 284)
text(364, 273, "phospholipase A2")
box(270, 284, 170, 28, ["arachidonic acid"], INK, PALE)
# COX branch
arrow(270, 298, 165, 334, OCHRE)
text(200, 306, "COX-1, COX-2", "end", OCHRE)
path("M203 332L190 312", RED, 5)
text(12, 330, "aspirin, ibuprofen", "start", RED)
text(12, 345, "block here", "start", RED)
box(90, 338, 160, 26, ["prostanoids"], OCHRE)
arrow(130, 364, 90, 394, OCHRE)
arrow(200, 364, 222, 394, OCHRE)
box(12, 394, 150, 56, ["PGE2, PGI2:", "vessels widen, nerve", "endings sensitive"], OCHRE)
box(172, 394, 120, 56, ["TXA2: platelets", "clump, vessels", "narrow"], OCHRE)
# LOX branch
arrow(440, 298, 545, 334, BLUE)
text(505, 306, "5-LOX", "start", BLUE)
box(480, 338, 150, 26, ["leukotrienes"], BLUE)
arrow(525, 364, 490, 394, BLUE)
arrow(590, 364, 618, 394, BLUE)
box(424, 394, 122, 56, ["LTB4: calls", "neutrophils"], BLUE)
box(556, 394, 122, 56, ["LTC4, D4, E4:", "airways narrow,", "vessels leak"], BLUE)
# lipoxins
arrow(355, 312, 355, 394, GREEN)
text(362, 340, "15-LOX with", "start", GREEN)
text(362, 355, "5-LOX", "start", GREEN)
box(302, 394, 112, 56, ["lipoxins:", "stop neutrophil", "recruitment"], GREEN, "#e4ebdb")
path("M87 450V478H340", GREEN, 1.8, "none", ' stroke-dasharray="6 4"')
path("M340 478H358V462", GREEN, 1.8, "none", ' stroke-dasharray="6 4"')
arrow(358, 462, 358, 451, GREEN)
text(100, 496, "the switch: PGE2 itself favours the enzymes that make lipoxins", "start", GREEN)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
