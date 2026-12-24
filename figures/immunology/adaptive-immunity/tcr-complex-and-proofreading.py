"""The T cell receptor complex and kinetic proofreading.

Left: receptor, CD3, co-receptor and CD28 between two cells. Right: chance that a binding lasts long enough for N steps.
Used by content/immunology/adaptive-immunity/t-cell-receptor.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/adaptive-immunity/tcr-complex-and-proofreading.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
LRED, LBLUE, LOCHRE, LGREEN = "#f2dcd7", "#d3e0ea", "#eadfc8", "#dfe8d3"
W, H = 680, 430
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


# ---- left: contact between the two cells
title(12, 20, "The contact between two cells", "start")
rect(12, 128, 340, 9, LBLUE, BLUE, 1.5)
text(16, 48, "T cell, inside", c=BLUE)
rect(12, 330, 340, 9, LOCHRE, OCHRE, 1.5)
text(16, 356, "dendritic cell, inside", c=OCHRE)

# TCR alpha and beta: V, C domains, stalk through the membrane
for x, n in ((150, "α"), (178, "β")):
    path(f"M{x + 12} 142V112", BLUE, 3)
    rect(x, 144, 24, 34, LBLUE, BLUE, 1.8, 5)
    text(x + 12, 166, "C" + n, "middle")
    rect(x, 180, 24, 34, LBLUE, BLUE, 1.8, 5)
    text(x + 12, 202, "V" + n, "middle")
# CD3 dimers and zeta tails with ITAMs (one per CD3 chain, three per zeta)
for x, n in ((108, 1), (126, 1), (222, 1), (240, 1)):
    path(f"M{x} 146V86", GREEN, 3)
    circle(x, 154, 8, LGREEN, GREEN, 1.8)
    circle(x, 96, 4, RED, RED, 1)
for x in (164, 188):
    path(f"M{x} 138V52", INK, 2.5)
    for y in (58, 74, 90):
        circle(x, y, 4, RED, RED, 1)
text(117, 182, "CD3", "middle", GREEN)
text(231, 182, "CD3", "middle", GREEN)
text(200, 48, "ζ ζ")
text(200, 78, "red dots: ITAMs", c=RED)
# peptide-MHC
path("M164 232q2 14 24 14t24 -14", OCHRE, 3, "none", ' transform="translate(-12 0)"')
rect(154, 246, 44, 66, LOCHRE, OCHRE, 1.8, 5)
path("M176 312V346", OCHRE, 3)
path("M164 230h24", RED, 5)
text(176, 284, "MHC", "middle")
text(146, 234, "peptide", "end", RED)
# co-receptor
path("M60 112V240q0 34 40 34h50", BLUE, 4)
text(52, 218, "CD4", "end", BLUE)
text(52, 233, "or CD8", "end", BLUE)
# CD28 and B7
path("M300 112V216", BLUE, 4)
path("M292 216h16", BLUE, 5)
path("M300 346V228", OCHRE, 4)
path("M292 226h16", OCHRE, 5)
text(310, 176, "CD28", c=BLUE)
text(310, 290, "CD80", c=OCHRE)
text(310, 305, "CD86", c=OCHRE)
text(176, 388, "signal 1: what is it?", "middle")
text(300, 388, "signal 2:", "middle")
text(300, 403, "danger?", "middle")

# ---- right: proofreading
title(388, 20, "Chance of completing N steps", "start")
X0, X1, Y0, Y1 = 424, 664, 330, 60
path(f"M{X0} {Y1}V{Y0}H{X1}", INK, 1.5)
for k, lab in ((0, "0"), (0.5, "0.5"), (1, "1")):
    y = round(Y0 - k * (Y0 - Y1))
    path(f"M{X0 - 5} {y}h5")
    text(X0 - 8, y + 4, lab, "end")


def px(tau):
    """log axis of mean binding time, 0.1 to 100 s"""
    from math import log10
    return round(X0 + (log10(tau) + 1) / 3 * (X1 - X0))


for t in (0.1, 1, 10, 100):
    path(f"M{px(t)} {Y0}v5")
    text(px(t), Y0 + 19, f"{t:g}", "middle")
text(544, 370, "mean binding time, seconds", "middle")
text(544, 386, "(each step takes 1 s on average)", "middle")
KP = 1.0
for n, c, dash in ((1, OCHRE, ' stroke-dasharray="3 3"'), (3, BLUE, ""), (10, RED, ' stroke-dasharray="8 4"')):
    pts = []
    for i in range(0, 61):
        t = 10 ** (-1 + 3 * i / 60)
        p = (KP / (KP + 1 / t)) ** n
        pts.append(f"{px(t)} {round(Y0 - p * (Y0 - Y1))}")
    path("M" + "L".join(pts), c, 2.2, "none", dash)
for t in (0.1, 1, 10):
    p = (KP / (KP + 1 / t)) ** 3
    circle(px(t), round(Y0 - p * (Y0 - Y1)), 4, "white", BLUE, 2)
text(488, 166, "N = 1", "end", OCHRE)
text(507, 266, "N = 3", "end", BLUE)
text(604, 250, "N = 10", "start", RED)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
