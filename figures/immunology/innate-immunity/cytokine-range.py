"""How far a cytokine acts.

Left: three distances of action. Right: concentration around one source, diffusion with consumption, for three numbers of consumers.
Used by content/immunology/innate-immunity/cytokines.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/innate-immunity/cytokine-range.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
LRED, LBLUE, LOCHRE, LGREEN = "#f2dcd7", "#d3e0ea", "#eadfc8", "#dfe8d3"
W, H = 680, 384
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


from math import exp


def cell(x, y, r, name, light, c, lx=0, ly=0):
    circle(x, y, r, light, c, 1.8)
    circle(x, y, round(r * 0.45), "white", c, 1.2)


def dots(pts):
    for x, y in pts:
        circle(x, y, 3, RED, RED, 1)


title(12, 20, "Who receives the signal?", "start")
# autocrine
cell(60, 86, 22, "", LBLUE, BLUE)
path("M78 72C112 44 124 104 88 98", RED, 1.8)
path("M80 95l10 -2l-2 10z", RED, 1, RED)
dots(((104, 66), (111, 80)))
text(140, 78, "autocrine:")
text(140, 94, "the cell that made it")
# paracrine
cell(60, 184, 22, "", LBLUE, BLUE)
cell(150, 164, 16, "", LOCHRE, OCHRE)
cell(150, 206, 16, "", LOCHRE, OCHRE)
arrow(84, 180, 130, 168, RED)
arrow(84, 190, 130, 202, RED)
dots(((98, 166), (112, 206), (114, 184)))
text(180, 180, "paracrine:")
text(180, 196, "neighbours")
# endocrine
cell(60, 292, 22, "", LBLUE, BLUE)
path("M84 292H112", RED, 1.8)
rect(114, 276, 70, 32, LRED, RED, 1.8, 0)
text(149, 324, "blood", "middle")
dots(((126, 286), (146, 297), (164, 287)))
arrow(186, 292, 212, 292, RED)
cell(234, 292, 16, "", LGREEN, GREEN)
text(258, 288, "endocrine:")
text(258, 304, "distant organs")
text(12, 364, "Red dots: cytokine molecules")

# right: plot, log scale
title(384, 20, "Concentration around one source", "start")
X0, X1, Y0, Y1 = 436, 660, 330, 60
path(f"M{X0} {Y1}V{Y0}H{X1}", INK, 1.5)
RMAX, DEC = 30, 3


def px(r):
    return round(X0 + (r - 1) / (RMAX - 1) * (X1 - X0))


def py(c):
    from math import log10
    return round(Y1 - log10(c) / DEC * (Y0 - Y1))


def conc(r, lam):
    """steady state of diffusion with uniform consumption, relative to r = 1"""
    return exp(-(r - 1) / lam) / r if lam else 1 / r


for c, s in ((1, "1"), (0.1, "0.1"), (0.01, "0.01"), (0.001, "0.001")):
    path(f"M{X0 - 5} {py(c)}h5")
    text(X0 - 8, py(c) + 4, s, "end")
for r in (1, 10, 20, 30):
    path(f"M{px(r)} {Y0}v5")
    text(px(r), Y0 + 19, r, "middle")
text(548, 370, "distance, in cell diameters", "middle")
text(384, 44, "relative to the value at 1 cell diameter")
for lam, c, dash in ((0, OCHRE, ' stroke-dasharray="3 3"'), (13.5, BLUE, ""), (3.5, RED, ' stroke-dasharray="8 4"')):
    pts = []
    r = 1.0
    while r <= RMAX:
        v = conc(r, lam)
        if v < 10 ** -DEC:
            break
        pts.append(f"{px(r)} {py(v)}")
        r += 0.5
    path("M" + "L".join(pts), c, 2.2, "none", dash)
for lam, c in ((13.5, BLUE), (3.5, RED)):
    circle(px(10), py(conc(10, lam)), 4, "white", c, 2)
text(660, 162, "no consumers", "end", OCHRE)
text(580, 210, "10 % consume", "start", BLUE)
text(540, 300, "all consume", "start", RED)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
