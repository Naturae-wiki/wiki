"""The class I and class II pathways of antigen processing.

One cell: cytosolic protein to class I on the left, ingested protein to class II on the right.
Used by content/immunology/antigen-presentation/antigen-processing-and-presentation.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/antigen-presentation/class-i-and-class-ii-pathways.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
LRED, LBLUE, LOCHRE, LGREEN = "#f2dcd7", "#d3e0ea", "#eadfc8", "#dfe8d3"
W, H = 680, 440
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


def wiggle(x, y, c):
    path(f"M{x} {y}q6 -16 12 0t12 0t12 0t12 0", c, 3)


def dots(x, y, n, c):
    for i in range(n):
        path(f"M{x + 11 * (i % 3)} {y + 11 * (i // 3)}h7", c, 3)


def mhc(x, y, c, light, plug=None):
    """MHC molecule with its groove on top, peptide or plug in the groove."""
    path(f"M{x} {y}v-14M{x - 9} {y - 14}h18v-10h-18z", c, 2, light)
    path(f"M{x - 12} {y - 34}q0 10 12 10t12 -10", c, 2.5)
    if plug:
        path(f"M{x - 7} {y - 34}h14", plug, 4)


# surface membrane, class I side and class II side
path("M10 98H670M10 104H670", INK, 1.5)
text(14, 120, "cell surface")
text(14, 92, "outside")
title(170, 20, "Class I: proteins of the cytosol")
title(500, 20, "Class II: proteins taken in")

# endoplasmic reticulum
rect(20, 330, 440, 96, LOCHRE, OCHRE, 2, 22)
text(36, 418, "endoplasmic reticulum")

# class I route
wiggle(24, 190, RED)
text(48, 214, "protein made", "middle")
text(48, 228, "in the cell", "middle")
arrow(80, 188, 112, 188)
for i in range(4):
    rect(120, 166 + 11 * i, 42, 10, LBLUE, BLUE, 1.5, 3)
text(141, 228, "1 proteasome", "middle")
arrow(170, 188, 198, 188)
dots(206, 178, 6, RED)
text(222, 160, "peptides", "middle")
arrow(222, 212, 222, 306)
rect(210, 312, 8, 36, "white", INK)
rect(226, 312, 8, 36, "white", INK)
text(202, 318, "2 TAP", "end")
arrow(222, 352, 262, 372, INK, 1.8)
mhc(284, 412, BLUE, LBLUE, RED)
text(246, 402, "3 loading", "end")
arrow(284, 366, 284, 112, BLUE)
mhc(284, 98, BLUE, LBLUE, RED)
text(268, 62, "class I + peptide", "end", BLUE)
text(268, 78, "read by CD8 T cells", "end")

# class II route
mhc(418, 412, GREEN, LGREEN, OCHRE)
text(396, 384, "a plugged", "end")
text(396, 398, "class II", "end")
arrow(418, 366, 450, 276, GREEN)
o.append(f'<ellipse cx="530" cy="222" rx="112" ry="62" fill="{LRED}" stroke="{RED}" stroke-width="2"/>')
text(530, 184, "acidic endosome", "middle")
dots(566, 208, 6, RED)
mhc(476, 248, GREEN, LGREEN, OCHRE)
text(530, 262, "c HLA-DM swaps", "middle")
text(530, 276, "CLIP for peptide", "middle")
wiggle(600, 48, RED)
text(624, 68, "ingested protein", "middle")
arrow(622, 76, 604, 162)
text(622, 134, "b uptake", "start")
arrow(468, 168, 430, 114, GREEN)
mhc(422, 98, GREEN, LGREEN, RED)
text(440, 62, "class II + peptide", "start", GREEN)
text(440, 78, "read by CD4 T cells")
# key
path("M484 346h16", RED, 4)
text(508, 350, "peptide or protein")
path("M484 368h16", OCHRE, 4)
text(508, 372, "invariant chain, later CLIP")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
