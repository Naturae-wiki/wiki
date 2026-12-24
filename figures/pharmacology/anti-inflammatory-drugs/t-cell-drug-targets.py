"""Where immunosuppressive and biologic drugs interrupt T cell activation, and what slower division does.

Used by content/pharmacology/anti-inflammatory-drugs/immunosuppressive-and-biologic-drugs.md.
Top: scheme, not to scale. Bottom: clone size 2^(t/T) for doubling times T of 12 h and 24 h (illustrative).
Writes a small hand-built SVG next to this script.
Run: python figures/pharmacology/anti-inflammatory-drugs/t-cell-drug-targets.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 520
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
B = ' font-weight="bold"'


def save():
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


PALE = "#f3ead9"
CELL = "#e8eef3"


def box(x, y, w, s, fill="white", h=26):
    rect(x, y - h / 2, w, h, fill, INK, 1.5, 5)
    text(x + w / 2, y + 4, s, "middle")


def drug(x, y, s, anchor="middle"):
    text(x, y, s, anchor, RED, B)


rect(8, 40, 96, 200, PALE, INK, 2, 18)
title(62, 30, "Presenting cell", "middle")
rect(196, 40, 326, 254, CELL, INK, 2, 22)
title(359, 30, "T cell", "middle")
title(612, 30, "Outside", "middle")
# signal 1
text(56, 86, "antigen", "middle")
text(56, 101, "on MHC", "middle")
arrow(106, 90, 170, 90)
text(138, 82, "signal 1", "middle")
box(174, 90, 44, "TCR")
arrow(218, 90, 254, 90)
text(236, 82, "Ca²⁺", "middle")
box(258, 90, 78, "calcineurin")
arrow(336, 90, 364, 90)
box(368, 90, 48, "NFAT")
arrow(416, 90, 440, 90)
box(444, 90, 70, "IL-2 gene", PALE)
drug(297, 58, "ciclosporin, tacrolimus")
block(297, 62, 297, 74)
# signal 2
text(56, 172, "CD80", "middle")
text(56, 187, "CD86", "middle")
arrow(106, 178, 168, 178)
box(172, 178, 48, "CD28")
path("M220 178H470", INK, 1.8)
arrow(470, 178, 470, 106)
text(330, 172, "signal 2 helps the gene", "middle")
block(140, 158, 140, 173)
drug(150, 138, "belatacept,")
drug(150, 153, "abatacept")
# signal 3
path("M500 103V212H150V256", BLUE, 1.8, "none", DASH)
arrow(150, 250, 170, 256, BLUE)
text(330, 206, "signal 3: IL-2 returns to the cell", "middle", BLUE)
box(174, 256, 50, "IL-2R")
arrow(224, 256, 246, 256)
box(250, 256, 40, "JAK")
arrow(290, 256, 312, 256)
box(316, 256, 50, "mTOR")
arrow(366, 256, 388, 256)
box(392, 256, 70, "new DNA")
arrow(462, 256, 484, 256)
text(488, 250, "two", "start", INK, B)
text(488, 265, "cells", "start", INK, B)
for x, l1, l2, y in ((176, "basiliximab", "", 312), (263, "tofacitinib", "", 312), (342, "sirolimus,", "everolimus", 312),
                     (438, "azathioprine,", "mycophenolate", 312)):
    block(x, y - 12, x, 273)
    drug(x, y, l1)
    if l2:
        drug(x, y + 15, l2)
# outside
for y, t1, d1, d2 in ((70, "TNF", "infliximab,", "etanercept"), (140, "IL-6 receptor", "tocilizumab", ""),
                      (196, "CD20 on B cells", "rituximab", ""), (252, "complement C5", "eculizumab", "")):
    box(556, y, 112, t1)
    drug(612, y + 28, d1)
    if d2:
        drug(612, y + 42, d2)
# clone size
path("M14 340H666", INK, 1)
title(14, 362, "Size of a clone (model): dividing every 12 h or every 24 h")
X = lambda d: 80 + d * 80
Y = lambda n: 490 - n * 11
path(f"M80 374V490H{X(5) + 6}", INK, 1.5)
for d in range(6):
    path(f"M{X(d)} 490v5", INK)
    text(X(d), 508, f"day {d}" if d else "0", "middle")
for n in (0, 5, 10):
    path(f"M75 {Y(n)}h5", INK)
    text(70, Y(n) + 4, 2 ** n, "end")
curve([(X(0), Y(0)), (X(5), Y(10))], BLUE, 2.4)
curve([(X(0), Y(0)), (X(5), Y(5))], RED, 2.4, DASH)
text(494, 384, "every 12 h: 1024 cells", "start", BLUE)
text(494, 439, "every 24 h: 32 cells", "start", RED)
save()
