"""Central tolerance in the thymus: the two tests, the fates by strength of binding, and the chance of missing a self antigen.

Counts out of 100 cells follow the estimates quoted in the page; the curves are (1 - p)^n.
Used by content/immunology/immune-tolerance/central-tolerance.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/immune-tolerance/thymic-selection.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
LRED, LBLUE, LOCHRE, LGREEN = "#f2dcd7", "#d3e0ea", "#eadfc8", "#dfe8d3"
W, H = 680, 412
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


# ---- left: a lobule of the thymus in section, capsule at the top
title(12, 20, "Two tests in the thymus")
rect(12, 34, 370, 134, LBLUE, BLUE, 1.8, 14)
rect(12, 168, 370, 118, LOCHRE, OCHRE, 1.8, 14)
text(22, 54, "CORTEX", c=BLUE)
text(22, 276, "MEDULLA", c=OCHRE)


def cells(x, y, n, c):
    """n small dots in rows of 10; one dot stands for one cell out of 100."""
    for i in range(n):
        o.append(f'<circle cx="{x + 7 * (i % 10)}" cy="{y + 7 * (i // 10)}" r="2.4" fill="{c}"/>')


cells(34, 72, 100, INK)
text(66, 156, "100 enter", "middle")
arrow(114, 104, 176, 104)
text(226, 78, "Test 1: does it", "middle", BLUE)
text(226, 93, "bind self MHC", "middle", BLUE)
text(226, 108, "at all?", "middle", BLUE)
arrow(270, 90, 288, 80, RED)
text(294, 74, "no: about 78", c=RED)
text(294, 89, "die unused", c=RED)
arrow(226, 116, 226, 190)
text(236, 156, "yes: about 22")
text(278, 238, "(partly done in", c=OCHRE, extra=' font-size="11"')
text(278, 252, "the cortex)", c=OCHRE, extra=' font-size="11"')
cells(192, 200, 22, INK)
text(278, 192, "Test 2: does it", c=OCHRE)
text(278, 207, "bind self too", c=OCHRE)
text(278, 222, "tightly?", c=OCHRE)
arrow(222, 226, 222, 250, RED)
text(212, 268, "yes: about 17 die", "middle", RED)
arrow(182, 210, 130, 210, GREEN)
cells(86, 207, 5, GREEN)
text(22, 194, "about 5 leave", c=GREEN)
arrow(80, 210, 2, 210, GREEN)

# ---- bottom: fate against strength of binding
title(12, 316, "Fate by strength of binding to self")
bands = [(12, 72, "none", "death by", "neglect", "white", INK), (84, 116, "weak", "becomes a", "naive T cell", LGREEN, GREEN),
         (200, 92, "medium", "often a", "regulatory cell", LOCHRE, OCHRE), (292, 90, "strong", "removal", "", LRED, RED)]
for x, w, s, l1, l2, lc, c in bands:
    rect(x, 330, w, 26, lc, c, 1.5)
    text(x + w // 2, 347, s, "middle", INK, ' font-weight="bold"')
    text(x + w // 2, 374, l1, "middle", INK, ' font-size="11"')
    if l2:
        text(x + w // 2, 388, l2, "middle", INK, ' font-size="11"')

# ---- right: chance of missing an antigen
X0, Y0, SX, SY = 442, 370, 0.7, 290
title(410, 20, "Chance of missing one antigen")
text(410, 40, "p = share of medullary cells showing it")
path(f"M{X0} 74V{Y0}H{X0 + 218}", INK, 1.2)
for v in (0, 0.25, 0.5, 0.75, 1):
    y = round(Y0 - SY * v)
    path(f"M{X0 - 4} {y}H{X0}", INK, 1)
    text(X0 - 7, y + 4, f"{v:g}", "end", INK, ' font-size="11"')
for n in (0, 100, 200, 300):
    x = round(X0 + SX * n)
    path(f"M{x} {Y0}V{Y0 + 4}", INK, 1)
    text(x, Y0 + 17, f"{n}", "middle", INK, ' font-size="11"')
text(X0 + 105, Y0 + 34, "medullary cells inspected, n", "middle")
for p, c, e in ((0.01, RED, ""), (0.02, OCHRE, ' stroke-dasharray="7 3"'), (0.05, BLUE, ' stroke-dasharray="2 3"')):
    curve([(X0 + SX * n, Y0 - SY * (1 - p) ** n) for n in range(0, 301, 10)], c, 2.2, e)
    print(p, {n: round((1 - p) ** n, 4) for n in (100, 200, 300)})
for i, (n, c, e) in enumerate((("p = 1 %", RED, ""), ("p = 2 %", OCHRE, ' stroke-dasharray="7 3"'), ("p = 5 %", BLUE, ' stroke-dasharray="2 3"'))):
    path(f"M560 {100 + 22 * i}H592", c, 2.2, "none", e)
    text(600, 104 + 22 * i, n, c=c)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
