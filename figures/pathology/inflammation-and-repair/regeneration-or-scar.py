"""The two questions that decide between regeneration and scar, with the two results drawn.

Schematic, not to scale.
Used by content/pathology/inflammation-and-repair/tissue-regeneration-and-repair.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/inflammation-and-repair/regeneration-or-scar.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
PALE, SKY, SAND = "#f3ead9", "#c9d8e4", "#e2cfae"
W, H = 680, 430
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="middle", c=INK, bold=False):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    b = ' font-weight="bold"' if bold else ""
    for i, line in enumerate(s.split("|")):
        o.append(f'<text x="{x}" y="{y + 15 * i}"{a}{f}{b}>{line}</text>')


def path(d, c=INK, w=1.5, fill="none", dash=""):
    e = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{e}/>')


def circle(x, y, r, fill="white", c=INK, w=1.5):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>')


def rect(x, y, w, h, fill="white", c=INK, sw=1.5, r=0):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def cell(x, y, new=False):
    rect(x, y, 26, 34, SKY if new else PALE, BLUE if new else INK, 1.5, 4)
    circle(x + 13, y + 18, 5, BLUE if new else SAND, BLUE if new else INK, 1.2)


# questions
rect(16, 30, 130, 62, "white", INK, 1.5, 6)
text(81, 50, "Injury|debris cleared,|cause gone")
arrow(148, 61, 184, 61)
rect(188, 30, 190, 62, PALE, INK, 1.5, 6)
text(283, 50, "1", c=INK, bold=True)
text(283, 66, "Can the surviving|cells divide?")
arrow(380, 61, 446, 61, GREEN)
text(412, 53, "yes", c=GREEN)
rect(450, 30, 214, 62, PALE, INK, 1.5, 6)
text(557, 50, "2", bold=True)
text(557, 66, "Is the framework (matrix)|still intact?")
# results
path("M557 94V176", GREEN, 1.8)
arrow(557, 150, 557, 184, GREEN)
text(566, 134, "yes", "start", GREEN)
path("M283 94V150", RED, 1.8)
arrow(283, 150, 200, 184, RED)
text(276, 124, "no: heart muscle,|neurons", "end", RED)
path("M480 94L250 184", RED, 1.8)
arrow(480, 94, 250, 184, RED)
text(382, 112, "no", "end", RED)
text(170, 206, "Scar", bold=True)
text(500, 206, "Regeneration", bold=True)
# scar drawing
for x in (24, 52, 80):
    cell(x, 230)
for x in (232, 260, 288):
    cell(x, 230)
path("M20 268H108M232 268H318", OCHRE, 4)
for y in range(238, 330, 11):
    path(f"M110 {y}q15 -7 30 0t30 0t30 0t30 0", OCHRE, 2)
for x, y in ((138, 262), (196, 284), (150, 306)):
    path(f"M{x - 15} {y}Q{x} {y - 9} {x + 15} {y}Q{x} {y + 9} {x - 15} {y}Z", INK, 1.2, "white")
    circle(x, y, 2, INK)
circle(204, 246, 7, "white", RED, 2.5)
path("M20 268V332H318V268", INK, 1)
text(170, 352, "gap filled by collagen, fibroblasts, a few vessels")
text(170, 372, "strength, but no function", c=RED)
# regeneration drawing
for i in range(10):
    cell(362 + 28 * i, 230, 3 <= i <= 6)
path("M358 268H644", OCHRE, 4)
path("M358 268V332H644V268", INK, 1)
for x in (400, 500, 600):
    circle(x, 302, 7, "white", RED, 2.5)
text(500, 352, "new cells (blue) on an unbroken basement membrane")
text(500, 372, "structure and function return", c=GREEN)
# key
path("M150 402H186", OCHRE, 4)
text(194, 406, "basement membrane", "start")
circle(352, 402, 7, "white", RED, 2.5)
text(366, 406, "small vessel", "start")
path("M460 404q9 -7 18 0t18 0", OCHRE, 2)
text(504, 406, "collagen", "start")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
