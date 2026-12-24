"""Three routes by which recipient T cells recognise a graft, and what the size of the responding group means.

Top: direct, indirect and semi-direct recognition. Bottom: number of responding cells against rounds of division.
Used by content/immunology/transplant-immunology/allorecognition.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/transplant-immunology/allorecognition-routes.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
LRED, LBLUE, LOCHRE, LGREEN = "#f2dcd7", "#d3e0ea", "#eadfc8", "#dfe8d3"
W, H = 680, 494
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


def curve(pts, c, w=2.2, extra=""):
    path("M" + "L".join(f"{round(x)} {round(y)}" for x, y in pts), c, w, "none", extra)


from math import log2, log10

# ---- top: three routes. Blue = recipient, red = donor
title(12, 20, "Three routes to a foreign MHC molecule")
rect(400, 9, 14, 12, LBLUE, BLUE, 1.5)
text(420, 20, "recipient")
rect(500, 9, 14, 12, LRED, RED, 1.5, 0, ' stroke-dasharray="3 2"')
text(520, 20, "donor")
DASH = ' stroke-dasharray="5 3"'


def mhc(x, y, c, pep):
    """MHC molecule on a cell whose surface is at y, peptide in the groove."""
    e = DASH if c == RED else ""
    path(f"M{x - 5} {y + 10}V{y - 12}Q{x - 9} {y - 18} {x - 10} {y - 24}M{x + 5} {y + 10}V{y - 12}Q{x + 9} {y - 18} {x + 10} {y - 24}", c, 3.2)
    circle(x, y - 21, 5, pep, pep, 1)


def tcell(x, y):
    circle(x, y, 28, LBLUE, BLUE, 2)
    text(x, y + 4, "T cell", "middle")
    path(f"M{x - 4} {y + 28}V{y + 43}M{x + 4} {y + 28}V{y + 43}", BLUE, 3)


for i, (n, own) in enumerate((("Direct", RED), ("Indirect", BLUE), ("Semi-direct", BLUE))):
    x = 118 + 222 * i
    text(x, 48, n, "middle", INK, ' font-weight="bold"')
    tcell(x, 86)
    rect(x - 82, 158, 164, 62, LRED if own == RED else LBLUE, own, 2, 24, DASH if own == RED else "")
    text(x, 188, "donor dendritic cell" if own == RED else "recipient dendritic", "middle")
    if own == BLUE:
        text(x, 203, "cell", "middle")
    mhc(x, 158, RED if i != 1 else BLUE, OCHRE if i != 1 else RED)
for i, (a, b) in enumerate((("whole donor MHC", "on a donor cell"), ("piece of donor MHC", "in the recipient's MHC"),
                            ("whole donor MHC, moved", "to a recipient cell"))):
    x = 118 + 222 * i
    text(x, 240, a, "middle")
    text(x, 255, b, "middle")

# ---- bottom: growth from different starting numbers
title(12, 288, "A large start saves rounds of division")
X0, Y0, SX, SY = 62, 452, 30, 22
path(f"M{X0} 306V{Y0}H{X0 + 370}", INK, 1.2)
for e, s in ((2, "100"), (4, "10 000"), (6, "10⁶"), (8, "10⁸")):
    y = Y0 - SY * (e - 2)
    path(f"M{X0 - 4} {y}H{X0}", INK, 1)
    text(X0 - 7, y + 4, s, "end", INK, ' font-size="11"')
for g in range(0, 13, 2):
    path(f"M{X0 + SX * g} {Y0}V{Y0 + 4}", INK, 1)
    text(X0 + SX * g, Y0 + 17, f"{g}", "middle", INK, ' font-size="11"')
text(X0 + 185, Y0 + 34, "rounds of division", "middle")
NODE = 1e6
for share, c, e in ((0.1, RED, ""), (0.01, OCHRE, ' stroke-dasharray="8 3"'), (1e-4, BLUE, ' stroke-dasharray="2 3"')):
    n0 = NODE * share
    curve([(X0 + SX * g, Y0 - SY * (log10(n0 * 2**g) - 2)) for g in (0, 12)], c, 2.2, e)
    print(share, n0, "rounds to reach 1e5:", round(log2(1e5 / n0), 2))
y = Y0 - SY * 3
path(f"M{X0} {y}H{X0 + 370}", INK, 1, "none", ' stroke-dasharray="1 3"')
for g in (log2(10), log2(1000)):
    circle(round(X0 + SX * g), y, 4, "white", INK, 1.5)
for i, (l1, l2, c, e) in enumerate((("1 in 10 respond", "100 000 of 10⁶ cells", RED, ""),
                                    ("1 in 100 respond", "10 000 of 10⁶ cells", OCHRE, ' stroke-dasharray="8 3"'),
                                    ("1 in 10 000 respond", "100 of 10⁶ cells", BLUE, ' stroke-dasharray="2 3"'))):
    y = 322 + 46 * i
    path(f"M456 {y}H492", c, 2.2, "none", e)
    text(500, y + 4, l1, c=c)
    text(500, y + 19, l2)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
