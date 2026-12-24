"""Affinity maturation and class switching: germinal centre cycle, switch of the heavy chain locus, spread of a better clone.

Used by content/immunology/adaptive-immunity/affinity-maturation-and-class-switching.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/adaptive-immunity/germinal-centre-and-class-switch.py
"""
from math import atan2, cos, log, sin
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


# ---- left: germinal centre
title(12, 18, "The germinal centre cycle")
path("M160 40A145 175 0 0 0 160 390Z", BLUE, 2, LBLUE)
path("M176 40A145 175 0 0 1 176 390Z", OCHRE, 2, LOCHRE)
text(118, 88, "dark zone", "middle", BLUE, ' font-weight="bold"')
text(218, 88, "light zone", "middle", OCHRE, ' font-weight="bold"')
for x, y, c in ((70, 120, RED), (100, 112, INK), (128, 124, BLUE), (58, 146, INK), (92, 142, RED)):
    circle(x, y, 11, "white", c, 2)
path("M70 109v-6M92 131l4-5M128 113l5-4", RED, 2)
text(86, 178, "divide and", "middle")
text(86, 194, "mutate the V", "middle")
text(86, 210, "regions at random", "middle")
arrow(134, 132, 204, 132)
circle(222, 128, 12, "white", BLUE, 2)
path("M234 128h10", BLUE, 3)
path("M246 108L262 128L246 148M262 128H288M274 128V108M274 128V148", GREEN, 2.5)
for x, y in ((247, 128), (276, 106), (276, 150)):
    circle(x, y, 4, RED, RED)
text(244, 172, "take antigen from", "middle")
text(244, 188, "follicular", "middle", GREEN)
text(244, 203, "dendritic cells", "middle", GREEN)
arrow(236, 212, 236, 236)
circle(220, 258, 13, "white", BLUE, 2)
circle(254, 258, 13, LOCHRE, OCHRE, 2)
text(254, 262, "T", "middle", OCHRE, ' font-weight="bold"')
path("M233 258h8", GREEN, 3)
text(236, 290, "compete for help", "middle")
arrow(204, 262, 110, 230)
text(94, 270, "chosen cells", "middle")
text(100, 286, "go round again", "middle")
arrow(220, 300, 200, 326, RED)
text(180, 342, "no help:", "start", RED)
text(180, 357, "cell dies", "start", RED)
arrow(258, 300, 282, 402, GREEN)
text(330, 420, "leave as memory B cells or plasma cells", "end", GREEN)

path("M340 12V424", INK, 0.8, "none", ' stroke-dasharray="4 4"')

# ---- top right: class switch
title(354, 18, "Class switch in the DNA (simplified)")


def gene(x, y, s, fill, c, w=38):
    rect(x, y, w, 24, fill, c, 1.8, 3)
    text(x + w // 2, y + 16, s, "middle", c, ' font-weight="bold"')


text(354, 44, "before: IgM")
path("M354 66H672", INK, 1.5)
gene(358, 54, "VDJ", LRED, RED)
for x, s, f, c in ((422, "Cμ", LBLUE, BLUE), (512, "Cγ", LGREEN, GREEN), (572, "Cε", LOCHRE, OCHRE), (632, "Cα", "white", INK)):
    gene(x, 54, s, f, c, 34)
for x in (409, 499, 559, 619):
    circle(x, 66, 6, INK, INK)
path("M409 78V92H499V78", RED, 1.8)
text(454, 107, "cut out as DNA", "middle", RED)
text(530, 100, "black dots: switch regions", "start", INK, ' font-size="11"')
arrow(380, 86, 380, 124)
text(354, 144, "after: IgG, same VDJ")
path("M354 166H590", INK, 1.5)
gene(358, 154, "VDJ", LRED, RED)
for x in (409, 469, 529):
    circle(x, 166, 6, INK, INK)
for x, s, f, c in ((422, "Cγ", LGREEN, GREEN), (482, "Cε", LOCHRE, OCHRE), (542, "Cα", "white", INK)):
    gene(x, 154, s, f, c, 34)

path("M340 196H668", INK, 0.8, "none", ' stroke-dasharray="4 4"')

# ---- bottom right: spread of the better clone
title(354, 218, "Share of a better clone, from 1 %")
X0, Y0, PW, PH, N = 400, 384, 256, 144, 16


def px(n):
    return round(X0 + PW * n / N)


def py(p):
    return round(Y0 - PH * p)


def share(n, w, s0=0.01):
    odds = s0 / (1 - s0) * w ** n
    return odds / (1 + odds)


path(f"M{X0} {py(1)}V{Y0}H{X0 + PW}", INK, 1.5)
for v in (0, 0.5, 1):
    path(f"M{X0 - 4} {py(v)}H{X0}", INK, 1)
    text(X0 - 8, py(v) + 4, f"{100 * v:.0f} %", "end", INK, ' font-size="11"')
for n in (0, 4, 8, 12, 16):
    path(f"M{px(n)} {Y0}v4", INK, 1)
    text(px(n), Y0 + 18, n, "middle")
text(X0 + PW // 2, Y0 + 35, "rounds of selection", "middle")
for w, c, dash in ((2, RED, ""), (1.2, BLUE, ' stroke-dasharray="6 4"'), (1, INK, ' stroke-dasharray="2 4"')):
    path("M" + "L".join(f"{px(n)} {py(share(n, w))}" for n in range(N + 1)), c, 2.2, "none", dash)
half = log(99) / log(2)
path(f"M{X0} {py(0.5)}H{px(half)}V{Y0}", INK, 1, "none", ' stroke-dasharray="2 3"')
circle(px(half), py(0.5), 4, RED, RED)
text(px(9), py(0.70), "advantage 2 per round", "start", RED, ' font-size="11"')
text(px(8), py(0.18), "advantage 1.2", "start", BLUE, ' font-size="11"')
text(px(16), py(0.045), "none", "end", INK, ' font-size="11"')

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
