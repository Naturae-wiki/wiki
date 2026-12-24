"""Antibodies: domains of an IgG molecule, how the classes are assembled, and three ways of acting.

Used by content/immunology/adaptive-immunity/antibodies.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/adaptive-immunity/antibody-structure-and-action.py
"""
from math import atan2, cos, pi, sin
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


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    """Straight arrow with a filled head drawn as its own path."""
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def domain(x, y, a, name, fill, c):
    """One folded domain: an ellipse turned by a degrees, with an upright label."""
    o.append(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="13" fill="{fill}" stroke="{c}" stroke-width="1.8" '
             f'transform="rotate({a} {x} {y})"/>')
    text(x, y + 4, name, "middle", c, ' font-size="11"')


def small_y(x, y, a, s=1.0, c=BLUE, w=3):
    """Small antibody with its foot at x, y, pointing in direction a (degrees, 0 = up)."""
    r = a * pi / 180

    def pt(u, v):
        return f"{round(x + s * (u * cos(r) + v * sin(r)))} {round(y + s * (u * sin(r) - v * cos(r)))}"
    path(f"M{pt(0, 0)}L{pt(0, 18)}L{pt(-12, 34)}M{pt(0, 18)}L{pt(12, 34)}", c, w)


# ---- left: IgG and its domains
title(12, 18, "One IgG molecule")
CX = 146
for s in (-1, 1):
    ux, uy, nx, ny = 0.68, -0.73, 0.73, 0.68
    path(f"M{CX + s * 15} 202L{CX + s * 15} 184L{CX + s * 22} 174", BLUE, 2.5)
    for d, h, l in ((24, "CH1", "CL"), (71, "VH", "VL")):
        hx, hy = 18 + ux * d, 174 + uy * d
        f1, f2 = ((LRED, LRED) if h == "VH" else (LBLUE, LOCHRE))
        c1, c2 = ((RED, RED) if h == "VH" else (BLUE, OCHRE))
        domain(CX + s * round(hx), round(hy), -47 * s, h, f1, c1)
        domain(CX + s * round(hx + 27 * nx), round(hy + 27 * ny), -47 * s, l, f2, c2)
    for y, n in ((224, "CH2"), (269, "CH3")):
        domain(CX + s * 15, y, 90, "", LBLUE, BLUE)
        text(CX + s * 44, y + 4, n, "end" if s < 0 else "start", BLUE, ' font-size="11"')
path(f"M{CX - 15} 188H{CX + 15}M{CX - 15} 194H{CX + 15}", INK, 2)
text(CX + 28, 206, "hinge")
text(CX, 46, "two identical", "middle", RED)
text(CX, 62, "binding sites", "middle", RED)
arrow(CX - 50, 60, CX - 74, 86, RED, 1.4, 6)
arrow(CX + 50, 60, CX + 74, 86, RED, 1.4, 6)
text(12, 192, "Fab", "start", INK, ' font-weight="bold"')
text(12, 208, "binds antigen")
text(12, 292, "Fc", "start", INK, ' font-weight="bold"')
text(12, 308, "calls helpers")
text(12, 336, "blue", "start", BLUE, ' font-weight="bold"')
text(46, 336, "heavy chain, constant part")
text(12, 354, "ochre", "start", OCHRE, ' font-weight="bold"')
text(54, 354, "light chain, constant part")
text(12, 372, "red", "start", RED, ' font-weight="bold"')
text(40, 372, "variable part of both chains")
text(12, 400, "CH1, CH2, CH3, CL: constant domains")
text(12, 418, "VH, VL: variable domains")

path("M300 12V424", INK, 0.8, "none", ' stroke-dasharray="4 4"')

# ---- top right: assembly
title(316, 18, "How many units are joined")
small_y(362, 122, 0, 1.4)
text(362, 160, "IgG, IgD, IgE", "middle", INK, ' font-weight="bold"')
text(362, 177, "1 unit, 2 sites", "middle")
small_y(480, 100, -90, 1.2)
small_y(490, 100, 90, 1.2)
circle(485, 100, 5, OCHRE, OCHRE)
text(485, 132, "J chain", "middle", OCHRE, ' font-size="11"')
text(485, 160, "secreted IgA", "middle", INK, ' font-weight="bold"')
text(485, 177, "2 units, 4 sites", "middle")
for k in range(5):
    a = 36 + 72 * k
    small_y(round(608 + 15 * sin(a * pi / 180)), round(88 - 15 * cos(a * pi / 180)), a, 1.1)
circle(608, 88, 15, "none", BLUE, 2)
circle(608, 73, 5, OCHRE, OCHRE)
text(608, 160, "secreted IgM", "middle", INK, ' font-weight="bold"')
text(608, 177, "5 units, 10 sites", "middle")

path("M300 196H668", INK, 0.8, "none", ' stroke-dasharray="4 4"')

# ---- bottom right: three ways of acting
title(316, 218, "What a bound antibody does")
for x, s, t in ((372, "neutralise", ("toxin or virus", "cannot reach", "its receptor")),
                (494, "opsonise", ("phagocyte grips", "the Fc and", "swallows")),
                (612, "start complement", ("C1 binds several", "Fc parts on", "one surface"))):
    text(x, 242, s, "middle", INK, ' font-weight="bold"')
    for i, l in enumerate(t):
        text(x, 390 + 15 * i, l, "middle")
circle(372, 300, 17, LRED, RED, 2)
for a in (0, 120, 240):
    r = a * pi / 180
    small_y(round(372 + 45 * sin(r)), round(300 - 45 * cos(r)), a + 180, 0.8, BLUE, 2.5)
path("M328 372H416", INK, 3)
path("M372 372v-12M364 354q8 10 16 0", GREEN, 2.5)

circle(494, 274, 17, LRED, RED, 2)
small_y(469, 310, 35, 0.8, BLUE, 2.5)
small_y(519, 310, -35, 0.8, BLUE, 2.5)
path("M440 374Q442 330 494 326Q546 330 548 374Z", GREEN, 2, LGREEN)
for x, y in ((469, 334), (519, 334)):
    path(f"M{x} {y}V{y - 22}", GREEN, 5)
text(494, 358, "phagocyte", "middle", GREEN)

path("M560 366H666", RED, 3)
for x in (584, 612, 640):
    small_y(x, 330, 180, 0.95, BLUE, 2.5)
for x in (584, 612, 640):
    path(f"M612 288L{x} 322", OCHRE, 2)
    circle(x, 325, 5, OCHRE, OCHRE)
circle(612, 284, 13, LOCHRE, OCHRE, 2)
text(612, 288, "C1", "middle", OCHRE, ' font-size="11"')

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
