"""Clonal selection: a varied repertoire, selection of the matching clone, expansion, and its result.

Each clone has its own receptor shape (circle, square, triangle, diamond, cross). The number of
cells drawn is symbolic.

Used by content/immunology/adaptive-immunity/clonal-selection.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/adaptive-immunity/clonal-selection-steps.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 400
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


def circle(x, y, r, fill="white", c=INK, w=1.5, extra=""):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    """Straight arrow with a filled head drawn as its own path."""
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)

def cell(x, y, k, r=15):
    c = {"sq": RED, "ci": BLUE, "tr": GREEN, "di": OCHRE, "cr": INK}[k]
    circle(x, y, r, "white", INK, 1.5)
    s = round(r * 0.45)
    d = {"sq": f"M{x - s} {y - s}h{2 * s}v{2 * s}h{-2 * s}Z",
         "ci": f"M{x - s} {y}a{s} {s} 0 1 0 {2 * s} 0a{s} {s} 0 1 0 {-2 * s} 0",
         "tr": f"M{x} {y - s - 1}L{x + s + 1} {y + s}H{x - s - 1}Z",
         "di": f"M{x} {y - s - 2}L{x + s + 2} {y}L{x} {y + s + 2}L{x - s - 2} {y}Z",
         "cr": f"M{x - s} {y - s}l{2 * s} {2 * s}M{x + s} {y - s}l{-2 * s} {2 * s}"}[k]
    path(d, c, 2.5, c)


for x, n, s in ((75, 1, "Repertoire"), (245, 2, "Selection"), (415, 3, "Expansion"), (590, 4, "Outcome")):
    title(x, 24, f"{n}. {s}")
KINDS = ("ci", "tr", "sq", "di", "cr")
for i, k in enumerate(KINDS):
    cell(75, 80 + 55 * i, k, 17)
    if k != "cr":
        cell(230, 80 + 55 * i, k, 17)
path("M52 278L98 322M98 278L52 322", RED, 3)
text(75, 345, "clone against self:", "middle")
text(75, 360, "mostly removed early", "middle")
for x in (118, 292, 480):
    arrow(x, 190, x + 58, 190)
# antigen: a body with square knobs, touching the square-receptor cell
o.append(f'<rect x="250" y="183" width="14" height="14" fill="{RED}" stroke="{INK}"/>')
path("M264 172h16a18 18 0 0 1 0 36h-16Z", INK, 1.5, "#eadfc8")
text(262, 164, "antigen", "start", RED)
text(245, 300, "only the clone whose", "middle")
text(245, 315, "receptor fits is", "middle")
text(245, 330, "activated", "middle")
# expansion: 1, 2, 4, 8 cells by doubling
for j, n in enumerate((1, 2, 4, 8)):
    for i in range(n):
        y = round(190 + (i - (n - 1) / 2) * 31)
        cell(370 + 32 * j, y, "sq", 11)
text(415, 338, "repeated doubling:", "middle")
text(415, 353, "all daughters keep", "middle")
text(415, 368, "the same receptor", "middle")
for x, y in ((556, 76), (590, 76), (624, 76), (556, 110), (590, 110), (624, 110)):
    cell(x, y, "sq", 14)
text(590, 145, "effector cells:", "middle")
text(590, 160, "act now, most die", "middle")
for x in (566, 614):
    cell(x, 230, "sq", 14)
    circle(x, 230, 18, "none", INK, 1.2, ' stroke-dasharray="3 2"')
text(590, 270, "memory cells", "middle")
text(590, 285, "(dashed ring):", "middle")
text(590, 300, "persist, more", "middle")
text(590, 315, "numerous than the", "middle")
text(590, 330, "original clone", "middle")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
