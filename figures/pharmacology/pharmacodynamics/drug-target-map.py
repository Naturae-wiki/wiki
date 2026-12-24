"""Seven families of drug targets in a cell, and their share of targets and of drugs.

Used by content/pharmacology/pharmacodynamics/drug-target-families.md
Top: scheme, not to scale. Bottom: percentages given in the text of Santos et al. 2017,
Nat Rev Drug Discov, doi 10.1038/nrd.2016.230 (US-approved drugs), redrawn as bars.
Writes a small hand-built SVG next to this script.
Run: python figures/pharmacology/pharmacodynamics/drug-target-map.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 440
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">',
     f'<rect width="{W}" height="{H}" fill="white"/>']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{round(x)}" y="{round(y)}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="start"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def rect(x, y, w, h, fill="white", c=INK, sw=1.5, rx=0):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
             f'stroke="{c}" stroke-width="{sw}"/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def curve(pts, c, w=2.2, extra=""):
    path("M" + "L".join(f"{round(x)} {round(y)}" for x, y in pts), c, w, "none", extra)


DASH = ' stroke-dasharray="7 4"'
DOTS = ' stroke-dasharray="2 4"'
LONG = ' stroke-dasharray="12 4 2 4"'


def save():
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


S11 = ' font-size="11"'
title(20, 20, "Where the targets sit")
rect(20, 96, 454, 30, "#eadfc8", OCHRE, 1)
text(478, 98, "outside", "start", INK, S11)
text(478, 152, "inside", "start", INK, S11)
cols = ((76, "ligand-gated", "channel", "ions flow"), (167, "G-protein-", "coupled receptor", "G protein"),
        (258, "enzyme-linked", "receptor", "phosphate added"), (346, "voltage-gated", "channel", "ions flow"),
        (430, "transporter", "", "substance moved"), (524, "enzyme", "", "reaction"),
        (622, "nuclear", "receptor", "genes read"))
for x, a, b, act in cols:
    text(x, 46, a, "middle", INK, S11)
    text(x, 60, b, "middle", INK, S11)
    text(x, 204, act, "middle", INK, S11)


def drug(x, y):
    path(f"M{x} {y - 6}l6 6l-6 6l-6 -6Z", INK, 1, RED)


# ligand-gated channel
rect(60, 88, 12, 46, "#d3e0ea", BLUE, 1.5, 5)
rect(80, 88, 12, 46, "#d3e0ea", BLUE, 1.5, 5)
drug(58, 86)
arrow(76, 78, 76, 166, BLUE)
# G-protein-coupled receptor: seven helices
d = "M140 96V126"
for k in range(6):
    x = 140 + 9 * k
    d += f"q4 12 9 0V96" if k % 2 == 0 else f"q4 -12 9 0V126"
path(d, GREEN, 3)
drug(167, 86)
o.append(f'<ellipse cx="172" cy="152" rx="20" ry="10" fill="#dfe8d3" stroke="{GREEN}" stroke-width="1.5"/>')
text(172, 156, "G", "middle", INK, S11)
arrow(172, 164, 172, 188, GREEN)
# enzyme-linked receptor: a pair
for x in (246, 270):
    path(f"M{x} 86V146", OCHRE, 4)
    rect(x - 9, 146, 18, 22, "#eadfc8", OCHRE, 1.5, 4)
drug(258, 82)
text(258, 187, "+ P", "middle", OCHRE)
# voltage-gated channel
rect(330, 88, 12, 46, "#d3e0ea", BLUE, 1.5, 5)
rect(350, 88, 12, 46, "#d3e0ea", BLUE, 1.5, 5)
text(324, 118, "+", "end", BLUE)
text(368, 118, "+", "start", BLUE)
drug(346, 122)
arrow(346, 140, 346, 166, BLUE)
# transporter
path("M412 92Q424 111 412 130H420Q436 111 420 92Z", GREEN, 1.5, "#dfe8d3")
path("M448 92Q436 111 448 130H440Q424 111 440 92Z", GREEN, 1.5, "#dfe8d3")
drug(430, 96)
arrow(430, 136, 430, 166, GREEN)
# enzyme
path("M540 116A20 20 0 1 0 540 142L526 129Z", OCHRE, 1.5, "#eadfc8")
drug(536, 129)
arrow(524, 156, 524, 186, OCHRE)
# nuclear receptor on DNA
rect(606, 118, 32, 26, "#d3e0ea", BLUE, 1.5, 8)
drug(622, 128)
path("M584 160q10 -14 19 0t19 0t19 0t19 0", INK, 1.5)
path("M584 160q10 14 19 0t19 0t19 0t19 0", INK, 1.5)
text(622, 187, "DNA", "middle", INK, S11)
drug(586, 84)
text(596, 88, "= drug", "start", INK, S11)

title(20, 244, "Share of human protein targets and of small-molecule drugs")
data = (("G-protein-coupled receptors", 12, 33), ("ion channels", 19, 18), ("nuclear receptors", 3, 16),
        ("protein kinases", 10, 3), ("everything else", 100 - 44, 100 - 70))
x0, unit = 220, 6.6
for i, (name, targets, drugs) in enumerate(data):
    y = 260 + 34 * i
    text(x0 - 10, y + 17, name, "end")
    rect(x0, y, round(targets * unit), 12, "white", BLUE, 1.5)
    rect(x0, y + 13, round(drugs * unit), 12, RED, RED, 1.5)
    text(x0 + targets * unit + 6, y + 10, f"{targets} %", "start", BLUE, S11)
    text(x0 + drugs * unit + 6, y + 23, f"{drugs} %", "start", RED, S11)
path(f"M{x0} 254V428")
rect(480, 350, 14, 12, "white", BLUE)
text(500, 360, "of targets")
rect(480, 370, 14, 12, RED, RED)
text(500, 380, "of drugs")

save()
