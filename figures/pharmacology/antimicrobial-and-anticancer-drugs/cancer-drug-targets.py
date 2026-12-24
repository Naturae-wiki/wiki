"""Where anticancer drug classes act on a dividing cell, and a model of repeated fractional killing.

Used by content/pharmacology/antimicrobial-and-anticancer-drugs/anticancer-drug-classes.md.
Top: scheme, not to scale. Bottom: illustrative model, sensitive cells times 0.01 at each course and times 4 between
courses; 1000 resistant cells are not killed and also grow times 4.
Writes a small hand-built SVG next to this script.
Run: python figures/pharmacology/antimicrobial-and-anticancer-drugs/cancer-drug-targets.py
"""
from math import atan2, cos, log10, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 590
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">',
     f'<rect width="{W}" height="{H}" fill="white"/>']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{round(x)}" y="{round(y)}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="start", c=INK):
    text(x, y, s, anchor, c, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def rect(x, y, w, h, fill="white", c=INK, sw=1.5, rx=0, extra=""):
    o.append(f'<rect x="{round(x)}" y="{round(y)}" width="{round(w)}" height="{round(h)}" rx="{rx}" fill="{fill}" '
             f'stroke="{c}" stroke-width="{sw}"{extra}/>')


def circle(x, y, r, fill="white", c=INK, w=1.5):
    o.append(f'<circle cx="{round(x)}" cy="{round(y)}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8, extra=""):
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w, "none", extra)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def block(x1, y1, x2, y2, c=RED, w=2.2, h=7):
    """Line ending in a bar: inhibition."""
    a = atan2(y2 - y1, x2 - x1)
    dx, dy = round(h * sin(a)), round(-h * cos(a))
    path(f"M{x1} {y1}L{x2} {y2}M{x2 - dx} {y2 - dy}L{x2 + dx} {y2 + dy}", c, w)


def curve(pts, c, w=2.2, extra=""):
    path("M" + "L".join(f"{round(x)} {round(y)}" for x, y in pts), c, w, "none", extra)


DASH = ' stroke-dasharray="7 4"'
DOTS = ' stroke-dasharray="2 4"'
B = ' font-weight="bold"'


def save():
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


CELL = "#e8eef3"
PALE = "#f3ead9"


def box(x, y, w, s, fill="white", h=26):
    rect(x, y - h / 2, w, h, fill, INK, 1.5, 5)
    text(x + w / 2, y + 4, s, "middle")


def drug(x, y, s, anchor="middle"):
    text(x, y, s, anchor, RED, B)


rect(130, 40, 372, 252, CELL, INK, 2, 22)
title(316, 30, "Tumour cell", "middle")
# growth signals
box(104, 76, 54, "HER2")
drug(48, 60, "trastuzumab")
block(48, 76, 97, 76)
box(204, 76, 80, "BCR-ABL1")
drug(354, 80, "imatinib")
block(322, 76, 292, 76)
path("M131 89V112H190M244 89V112H190", INK, 1.8)
arrow(190, 112, 190, 132)
text(256, 116, "signals to divide")
# cycle
for x, w, s, f in ((150, 80, "G1", "white"), (230, 100, "S: copy DNA", PALE), (330, 70, "G2", "white"), (400, 84, "M: divide", PALE)):
    box(x, 146, w, s, f)
# by phase
for x in (230, 280, 354, 442):
    block(x, 180, x, 163)
drug(188, 194, "palbociclib")
text(188, 209, "(CDK4/6)", "middle")
drug(280, 194, "antimetab-")
drug(280, 209, "olites")
drug(355, 194, "topoiso-")
drug(355, 209, "merase drugs")
drug(451, 194, "vinca and")
drug(451, 209, "taxane drugs")
path("M150 226V234H484V226", RED, 1.8)
drug(317, 251, "alkylating and platinum drugs")
text(317, 268, "damage DNA in any phase", "middle")
# T cell
circle(616, 146, 46, PALE, INK, 2)
text(618, 150, "T cell", "middle")
box(486, 66, 54, "PD-L1")
box(588, 91, 48, "PD-1")
path("M540 68L586 86", INK, 1.8, "none", DOTS)
drug(612, 40, "nivolumab")
block(612, 46, 612, 76)
arrow(568, 160, 506, 180, BLUE)
text(526, 206, "attack, held back", "start", BLUE)
text(526, 221, "while PD-1 is bound", "start", BLUE)
# model
path("M20 312H660", INK, 1)
title(20, 334, "Repeated killing (model): 99 % per course, regrowth × 4")
X = lambda n: 92 + 66 * n
Y = lambda v: 548 - 21 * log10(v)
path(f"M92 352V548H500", INK, 1.8)
for e, s in ((0, "1"), (3, "10³"), (6, "10⁶"), (9, "10⁹")):
    path(f"M87 {round(Y(10**e))}H92")
    text(82, Y(10**e) + 4, s, "end")
for n in range(7):
    path(f"M{X(n)} 548v5")
    text(X(n), 567, str(n), "middle")
text(290, 583, "courses given, each with the regrowth after it", "middle")
text(20, 352, "cells")
pts = []
for n in range(6):
    v = 1e9 * 0.04**n
    pts += [(X(n), Y(v)), (X(n), Y(v * 0.01)), (X(n + 1), Y(v * 0.04))]
curve(pts, BLUE)
curve([(X(0), Y(1e3)), (X(6), Y(1e3 * 4**6))], RED, 2.4, DASH)
text(512, 413, "resistant cells:", "start", RED)
text(512, 428, "4 × 10⁶ after 6", "start", RED)
text(512, 530, "sensitive cells:", "start", BLUE)
text(512, 545, "4 after 6", "start", BLUE)
save()
