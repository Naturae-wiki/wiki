"""B cell activation: with T cell help in four steps, without help, and why repetition matters.

Used by content/immunology/adaptive-immunity/b-cell-activation.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/adaptive-immunity/b-cell-activation-routes.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
LRED, LBLUE, LOCHRE, LGREEN = "#f2dcd7", "#d3e0ea", "#eadfc8", "#dfe8d3"
W, H = 680, 434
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


def receptor(x, y, up=True, c=BLUE):
    """Y-shaped receptor whose foot is at x, y."""
    s = -1 if up else 1
    path(f"M{x} {y}v{8 * s}l-5 {8 * s}M{x} {y + 8 * s}l5 {8 * s}", c, 2.2)


def bcell(x, y, r=30, name="B"):
    circle(x, y, r, LBLUE, BLUE, 2)
    text(x, y + 5, name, "middle", BLUE, ' font-weight="bold"')


# ---- top: with help
title(12, 18, "With T cell help (typical for proteins)")
for x, s in ((90, "1 bind"), (252, "2 take up, present"), (420, "3 get help"), (590, "4 multiply, specialise")):
    text(x, 42, s, "middle", INK, ' font-weight="bold"')
bcell(90, 132)
for x, y in ((76, 105), (90, 102), (104, 105)):
    receptor(x, y)
path("M66 84Q90 70 114 84Q90 92 66 84Z", RED, 1.8, LRED)
text(90, 66, "antigen", "middle", RED)
text(90, 184, "receptors gathered,", "middle")
text(90, 200, "signal starts", "middle")
arrow(136, 132, 194, 132)

bcell(244, 132, 34, "")
text(236, 158, "B", "middle", BLUE, ' font-weight="bold"')
path("M218 118Q228 108 238 118Q228 126 218 118Z", RED, 1.6, LRED)
arrow(240, 124, 268, 131, RED, 1.5, 6)
path("M277 124h12M277 140h12M289 120v24", GREEN, 2.4)
circle(295, 132, 4, RED, RED)
text(252, 74, "peptide on", "middle", GREEN)
text(252, 90, "MHC class II", "middle", GREEN)
text(252, 184, "antigen cut up, one of", "middle")
text(252, 200, "its peptides displayed", "middle")
arrow(312, 132, 350, 132)

bcell(382, 132, 26)
circle(462, 132, 26, LOCHRE, OCHRE, 2)
text(462, 137, "T", "middle", OCHRE, ' font-weight="bold"')
path("M408 124h12M436 124h-12", GREEN, 2.4)
circle(422, 124, 4, RED, RED)
path("M407 142h13", BLUE, 3)
path("M437 142h-15", OCHRE, 3)
text(422, 78, "peptide seen,", "middle", GREEN)
text(422, 93, "CD40L on CD40", "middle", OCHRE)
text(422, 184, "helper T cell also gives", "middle")
text(422, 200, "cytokines such as IL-21", "middle")

arrow(494, 122, 522, 88)
arrow(494, 142, 522, 166)
rect(526, 56, 146, 50, LGREEN, GREEN, 1.6, 8)
text(599, 77, "outside the follicle:", "middle")
text(599, 94, "quick plasma cells", "middle", GREEN, ' font-weight="bold"')
rect(526, 122, 146, 82, LGREEN, GREEN, 1.6, 8)
text(599, 141, "germinal centre:", "middle")
text(599, 159, "memory B cells,", "middle", GREEN, ' font-weight="bold"')
text(599, 176, "long-lived", "middle", GREEN, ' font-weight="bold"')
text(599, 193, "plasma cells", "middle", GREEN, ' font-weight="bold"')

path("M12 220H668", INK, 0.8, "none", ' stroke-dasharray="4 4"')

# ---- bottom left: no help
title(12, 244, "Without help (some polysaccharides)")
circle(130, 440, 100, LBLUE, BLUE, 2)
o.append('<rect x="0" y="392" width="300" height="160" fill="white"/>')
path("M42 392H218", BLUE, 1, "none", ' stroke-dasharray="3 3"')
text(130, 380, "B cell", "middle", BLUE, ' font-weight="bold"')
for x, y in ((78, 353), (104, 343), (130, 340), (156, 343), (182, 353)):
    receptor(x, y)
path("M62 325Q130 300 198 325", RED, 2)
for x, y in ((78, 328), (104, 319), (130, 316), (156, 319), (182, 328)):
    rect(x - 5, y - 5, 10, 10, RED, RED, 1)
text(130, 276, "one long molecule,", "middle", RED)
text(130, 292, "the same epitope many times", "middle", RED)
arrow(232, 362, 262, 362)
text(268, 352, "plasma cells")
text(268, 368, "within days,")
text(268, 384, "mostly IgM")

# ---- bottom right: computed plot
X0, Y0, PW, PH, N = 440, 392, 220, 122, 30
title(392, 244, "Chance that 2 or more epitopes bind")


def px(n):
    return round(X0 + PW * n / N)


def py(p):
    return round(Y0 - PH * p)


def two_or_more(n, p):
    return 1 - (1 - p) ** n - n * p * (1 - p) ** (n - 1)


path(f"M{X0} {py(1)}V{Y0}H{X0 + PW}", INK, 1.5)
for v in (0, 0.5, 1):
    path(f"M{X0 - 4} {py(v)}H{X0}", INK, 1)
    text(X0 - 8, py(v) + 4, f"{v:g}", "end")
for n in (1, 10, 20, 30):
    path(f"M{px(n)} {Y0}v4", INK, 1)
    text(px(n), Y0 + 18, n, "middle")
text(X0 + PW // 2, Y0 + 34, "epitopes on one antigen", "middle")
for p, c, dash in ((0.2, RED, ""), (0.05, BLUE, ' stroke-dasharray="6 4"')):
    path("M" + "L".join(f"{px(n)} {py(two_or_more(n, p))}" for n in range(1, N + 1)), c, 2.2, "none", dash)
for n in (1, 2, 5, 20):
    circle(px(n), py(two_or_more(n, 0.2)), 3, RED, RED)
text(px(13), py(0.62), "each binds with", "start", RED, ' font-size="11"')
text(px(13), py(0.51), "chance 0.2", "start", RED, ' font-size="11"')
text(px(21), py(0.10), "chance 0.05", "start", BLUE, ' font-size="11"')

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
