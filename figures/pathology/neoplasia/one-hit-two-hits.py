"""One altered copy makes an oncogene act; a tumour suppressor must lose both. Below, the two
roads to retinoblastoma and the share of carriers with tumours in no, one or both eyes.

Bars: Poisson statistics with a mean of 3 tumours per carrier (Knudson, 1971), split between two eyes.
Used by content/pathology/neoplasia/oncogenes-and-tumour-suppressor-genes.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/neoplasia/one-hit-two-hits.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
PALE, SKY, SAND = "#f3ead9", "#c9d8e4", "#e2cfae"
W, H = 680, 520
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="middle", c=INK, bold=False):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    b = ' font-weight="bold"' if bold else ""
    for i, line in enumerate(s.split("|")):
        o.append(f'<text x="{x}" y="{y + 15 * i}"{a}{f}{b}>{line}</text>')


def path(d, c=INK, w=1.5, fill="none", dash=""):
    e = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{e}/>')


def circle(x, y, r, fill="white", c=INK, w=1.5):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>')


def rect(x, y, w, h, fill="white", c=INK, sw=1.5, r=0):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


from math import exp


def cell(x, y, a, b, r=20, tumour=False):
    """Cell with two copies of a gene: g working, x lost, s stuck on."""
    circle(x, y, r, SAND if tumour else PALE, RED if tumour else INK, 3 if tumour else 1.5)
    for dx, k in ((-6, a), (6, b)):
        X, h = x + dx, 9
        if k == "g":
            rect(X - 3, y - h, 6, 2 * h, GREEN, GREEN, 1)
        elif k == "s":
            path(f"M{X} {y - h - 2}l7 {h + 2}l-7 {h + 2}l-7 {-h - 2}Z", RED, 1, RED)
        else:
            rect(X - 3, y - h, 6, 2 * h, "white", INK, 1)
            path(f"M{X - 5} {y - 5}l10 10m0 -10l-10 10", RED, 2)


text(150, 24, "Oncogene: one copy is enough", bold=True)
cell(70, 66, "g", "g")
arrow(98, 66, 142, 66)
text(120, 56, "1 hit")
cell(170, 66, "g", "s", tumour=True)
text(70, 104, "divides when|told to")
text(176, 104, "signal always on")
path("M300 12V130", INK, 1, "none", "4 4")
text(490, 24, "Tumour suppressor: both copies must fail", bold=True)
cell(350, 66, "g", "g")
arrow(378, 66, 446, 66)
text(411, 56, "1st hit")
cell(474, 66, "g", "x")
arrow(502, 66, 570, 66)
text(535, 56, "2nd hit")
cell(598, 66, "x", "x", tumour=True)
text(350, 104, "brake works")
text(474, 104, "brake still holds")
text(598, 104, "no brake")
path("M16 142H664", INK, 1)
text(16, 166, "Retinoblastoma", "start", bold=True)
for y, kind in ((200, "First hit inherited"), (310, "No inherited hit")):
    text(16, y, kind, "start", BLUE, True)
Y = 242
for i in range(4):
    cell(38 + 44 * i, Y, "g", "x")
arrow(200, Y, 256, Y)
for i in range(4):
    cell(284 + 44 * i, Y, "x" if i in (0, 2) else "g", "x", tumour=i in (0, 2))
text(228, Y - 10, "1 hit")
text(16, Y + 38, "every cell already carries one hit", "start")
text(270, Y + 38, "several tumours, early", "start", RED)
Y = 352
for i in range(4):
    cell(38 + 44 * i, Y, "g", "g")
arrow(200, Y, 256, Y)
text(228, Y - 10, "2 hits")
for i in range(4):
    cell(284 + 44 * i, Y, "x" if i == 1 else "g", "x" if i == 1 else "g", tumour=i == 1)
text(16, Y + 38, "both hits must fall in one cell line", "start")
text(270, Y + 38, "almost always one, later", "start", RED)
# bars
one = 1 - exp(-1.5)
vals = [("no tumour", exp(-3)), ("one eye", 2 * one * (1 - one)), ("both eyes", one * one)]
text(566, 166, "Carriers of the|inherited hit, %", bold=True)
path("M482 392H652", INK, 1.5)
for i, (n, v) in enumerate(vals):
    x, h = 490 + 56 * i, round(300 * v)
    rect(x, 392 - h, 40, h, SKY, BLUE, 1.5)
    text(x + 20, 392 - h - 7, f"{100 * v:.0f}")
    text(x + 20, 408, n.replace(" ", "|"))
text(566, 440, "calculated for a mean|of 3 tumours")
# key
rect(20, 474, 6, 18, GREEN, GREEN, 1)
text(34, 488, "working copy", "start")
path("M150 472l7 11l-7 11l-7 -11Z", RED, 1, RED)
text(164, 488, "copy stuck on", "start")
rect(280, 474, 6, 18, "white", INK, 1)
path("M278 478l10 10m0 -10l-10 10", RED, 2)
text(296, 488, "lost copy", "start")
circle(400, 483, 11, SAND, RED, 3)
text(420, 488, "cell that divides without control", "start")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
