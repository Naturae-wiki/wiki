"""Regulatory T cells: how they restrain others, where they come from, and how their number sets the reach of IL-2.

Used by content/immunology/immune-tolerance/regulatory-t-cells.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/immune-tolerance/regulatory-t-cells-and-il2.py
"""
from math import atan2, cos, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
LRED, LBLUE, LOCHRE, LGREEN = "#f2dcd7", "#d3e0ea", "#eadfc8", "#dfe8d3"
W, H = 680, 432
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="start"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def circle(x, y, r, fill="white", c=INK, w=1.5):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>')


def rect(x, y, w, h, fill="white", c=INK, sw=1.5, rx=0, extra=""):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
             f'stroke="{c}" stroke-width="{sw}"{extra}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    """Straight arrow with a filled head drawn as its own path."""
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def cell(x, y, r, s, fill, c, size=12):
    circle(x, y, r, fill, c, 2)
    if s:
        text(x, y + 4, s, "middle", c, f' font-weight="bold" font-size="{size}"')


def block(x1, y1, x2, y2, c=GREEN):
    """Line ending in a bar: restrains."""
    a = atan2(y2 - y1, x2 - x1)
    dx, dy = round(8 * sin(a)), round(8 * cos(a))
    path(f"M{x1} {y1}L{x2} {y2}M{x2 - dx} {y2 + dy}L{x2 + dx} {y2 - dy}", c, 2.2)


# ---- left top: mechanisms
title(12, 18, "Four ways to restrain others")
cell(186, 142, 28, "Treg", LGREEN, GREEN)
text(98, 44, "takes up IL-2", "middle", INK, ' font-weight="bold"')
for x, y in ((70, 66), (88, 82), (62, 90), (104, 66), (118, 88)):
    circle(x, y, 4, RED, RED)
arrow(126, 94, 160, 121, RED, 1.8, 7)
text(74, 112, "less left for", "middle")
text(74, 127, "other T cells", "middle")

text(280, 44, "strips co-stimulation", "middle", INK, ' font-weight="bold"')
cell(284, 84, 21, "DC", LOCHRE, OCHRE)
path("M266 98l-9 7M272 104l-6 9", OCHRE, 3)
path("M212 128L250 110", GREEN, 2.2)
circle(255, 109, 5, "white", GREEN, 2)
text(262, 124, "CTLA-4 pulls off", "start", INK, ' font-size="11"')
text(262, 138, "CD80, CD86", "start", INK, ' font-size="11"')

text(84, 246, "calming cytokines", "middle", INK, ' font-weight="bold"')
cell(66, 200, 18, "T", LBLUE, BLUE)
for x, y in ((146, 170), (134, 160), (124, 178)):
    circle(x, y, 4, GREEN, GREEN)
block(114, 180, 90, 192)
text(84, 262, "IL-10, TGF-β", "middle")

text(292, 246, "can kill", "middle", INK, ' font-weight="bold"')
o.append(f'<circle cx="292" cy="200" r="18" fill="{LBLUE}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="4 4"/>')
text(292, 204, "T", "middle", BLUE, ' font-weight="bold"')
arrow(214, 158, 270, 188, RED, 1.8, 7)
text(292, 262, "granzyme, perforin", "middle")

path("M12 278H352", INK, 0.8, "none", ' stroke-dasharray="4 4"')

# ---- left bottom: origins
title(12, 300, "Two origins")
for y, a, b, m, n in ((332, "young cell in", "the thymus", "fairly strong bond to self", "thymic Treg"),
                      (390, "naive CD4 cell", "in the tissues", "antigen with TGF-β", "peripheral Treg")):
    text(12, y, a)
    text(12, y + 16, b)
    arrow(112, y + 4, 250, y + 4)
    text(181, y - 5, m, "middle", INK, ' font-size="11"')
    text(258, y + 8, n, "start", GREEN, ' font-weight="bold" font-size="11"')

path("M364 12V426", INK, 0.8, "none", ' stroke-dasharray="4 4"')

# ---- right: reach of IL-2
title(376, 18, "How far IL-2 reaches")
text(376, 38, "range in cell diameters")
X0, Y0, PW, PH = 410, 380, 244, 320


def px(f):
    return round(X0 + PW * f / 0.3)


def py(v):
    return round(Y0 - PH * v / 30)


def reach(f):
    """Range from the value 3.5 measured with every cell consuming."""
    return 3.5 / sqrt(f)


path(f"M{X0} {py(30)}V{Y0}H{X0 + PW}", INK, 1.5)
for v in (0, 10, 20, 30):
    path(f"M{X0 - 4} {py(v)}H{X0}", INK, 1)
    text(X0 - 8, py(v) + 4, v, "end")
for f in (0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3):
    path(f"M{px(f)} {Y0}v4", INK, 1)
    if round(f * 100) % 10 == 0:
        text(px(f), Y0 + 18, f"{100 * f:.0f} %", "middle")
text(X0 + PW // 2, Y0 + 36, "share of cells that consume IL-2", "middle")
rect(px(0.05), py(30), px(0.15) - px(0.05), PH, LGREEN, LGREEN, 0)
text(px(0.1), py(28.4), "regulatory", "middle", GREEN, ' font-size="11"')
text(px(0.1), py(27.1), "cells: 5 to 15 %", "middle", GREEN, ' font-size="11"')
text(px(0.1), py(25.8), "of helper cells", "middle", GREEN, ' font-size="11"')
fs = [0.0137 + (0.3 - 0.0137) * (k / 24) ** 2 for k in range(25)]
path("M" + "L".join(f"{px(f)} {py(reach(f))}" for f in fs), RED, 2.2)
for f in (0.05, 0.1, 0.15):
    circle(px(f), py(reach(f)), 4, RED, RED)
    text(px(f) + (6 if f == 0.05 else -34 if f == 0.1 else 2), py(reach(f)) + (-6 if f < 0.1 else 18 if f == 0.1 else -8), f"{reach(f):.1f}", "start", RED)
path(f"M{px(0.1)} {py(13.5 + 1.6)}V{py(13.5 - 1.6)}M{px(0.1) - 4} {py(15.1)}h8M{px(0.1) - 4} {py(11.9)}h8", BLUE, 2)
rect(px(0.1) - 4, py(13.5) - 4, 8, 8, BLUE, BLUE, 1)
text(px(0.16), py(17.2), "square: measured", "start", BLUE, ' font-size="11"')
text(px(0.16), py(15.9), "with 10 % consumers", "start", BLUE, ' font-size="11"')
path(f"M{px(0.158)} {py(16.2)}L{px(0.112)} {py(14)}", BLUE, 1)
text(px(0.19), py(5.6), "line: formula", "start", RED, ' font-size="11"')

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
