"""V(D)J recombination of a heavy chain locus.

Germline locus, D-J joining, V-DJ joining, and the make-up of the junction.
Used by content/immunology/adaptive-immunity/vdj-recombination.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/adaptive-immunity/vdj-recombination-steps.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
LRED, LBLUE, LOCHRE, LGREEN = "#f2dcd7", "#d3e0ea", "#eadfc8", "#dfe8d3"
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


FILL = {"V": (LBLUE, BLUE), "D": (LOCHRE, OCHRE), "J": (LGREEN, GREEN), "C": ("white", INK)}


def seg(x, y, name, w=30):
    f, c = FILL[name[0]]
    rect(x, y - 12, w, 24, f, c, 1.8, 3)
    text(x + w // 2, y + 4, name, "middle")


def dna(x1, x2, y):
    path(f"M{x1} {y}H{x2}", INK, 2)


def loop(x, y, lines):
    """Excised DNA circle with its closed signal joint."""
    circle(x, y, 20, "white", RED, 2)
    path(f"M{x} {y - 26}v12", RED, 3)
    for i, s in enumerate(lines):
        text(x + 30, y - 2 + 15 * i, s)


# 1 germline
text(12, 22, "1  Inherited order, in every cell of the body")
dna(12, 520, 50)
for x, n in ((24, "V1"), (70, "V2"), (116, "V3"), (196, "D1"), (242, "D2"), (288, "D3"), (354, "J1"), (400, "J2"), (470, "C")):
    seg(x, 50, n)
text(535, 54, "(few segments shown)")
arrow(220, 72, 220, 102)
text(232, 92, "RAG cuts beside D2 and J1; the ends are joined")

# 2 DJ
dna(12, 520, 126)
for x, n in ((24, "V1"), (70, "V2"), (116, "V3"), (196, "D1"), (242, "D2"), (274, "J1"), (320, "J2"), (470, "C")):
    seg(x, 126, n)
loop(556, 126, ("circle: D3,", "lost"))
arrow(220, 148, 220, 178)
text(232, 168, "RAG cuts beside V2 and D2")

# 3 VDJ
dna(12, 520, 202)
for x, n in ((24, "V1"), (70, "V2"), (102, "D2"), (134, "J1"), (180, "J2"), (470, "C")):
    seg(x, 202, n)
loop(556, 202, ("circle: V3 and", "D1, lost"))
text(12, 242, "The exon V2-D2-J1 is copied into RNA; splicing then connects it to C.")

# junction zoom
path("M12 262H668", INK, 1, "none", ' stroke-dasharray="4 4"')
title(12, 288, "Close-up of the two joints", "start")
y = 330
rect(30, y - 14, 150, 28, LBLUE, BLUE, 1.8)
text(105, y + 4, "end of V2", "middle")
rect(250, y - 14, 90, 28, LOCHRE, OCHRE, 1.8)
text(295, y + 4, "D2", "middle")
rect(410, y - 14, 150, 28, LGREEN, GREEN, 1.8)
text(485, y + 4, "start of J1", "middle")
for x in (180, 340):
    rect(x, y - 14, 70, 28, LRED, RED, 1.8)
    text(x + 35, y + 4, "P + N", "middle", RED)
path("M150 366v8H446v-8", INK, 1.5)
text(298, 392, "CDR3, the loop that varies most", "middle")
text(12, 420, "P: a few letters left when the hairpin at a cut end is opened off centre")
text(12, 438, "N: letters added at random by the enzyme TdT, without a template")
text(12, 456, "Letters can also be lost from the ends of V, D and J before joining")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
