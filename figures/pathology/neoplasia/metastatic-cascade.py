"""The steps from a primary tumour to a distant colony, and how few cells are left after each.

The scene is schematic, not to scale. The probabilities in P are invented to illustrate the idea;
their product (1 in 10 000) respects the estimate that under 1 % of cells reaching the blood succeed.
Used by content/pathology/neoplasia/invasion-and-metastasis.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/neoplasia/metastatic-cascade.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
PALE, SKY, SAND = "#f3ead9", "#c9d8e4", "#e2cfae"
W, H = 680, 500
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


from math import log10


def tumour(x, y, r=9):
    circle(x, y, r, "#c98a7c", RED, 1.5)
    circle(x, y, 3, RED, RED)


def num(x, y, n):
    circle(x, y, 9, INK, INK)
    o.append(f'<text x="{x}" y="{y + 4}" text-anchor="middle" fill="white" font-weight="bold">{n}</text>')


# tissues
rect(16, 34, 250, 150, "#f8f3ea", "none", 0)
rect(420, 34, 244, 150, "#eef3ec", "none", 0)
text(20, 24, "Primary tumour", "start", bold=True)
text(660, 24, "Distant organ", "end", bold=True)
# epithelium with tumour
for x in (18, 42, 206, 230):
    rect(x, 52, 22, 36, PALE, INK, 1.2, 4)
    circle(x + 11, 72, 4, SAND, INK, 1)
for x, y in ((76, 50), (96, 46), (116, 48), (136, 46), (156, 49), (176, 50), (192, 60), (78, 72), (98, 66),
             (118, 68), (138, 66), (158, 70), (178, 74), (88, 88), (108, 86), (166, 88)):
    tumour(x, y)
path("M16 102H116M152 102H256", OCHRE, 4)
text(20, 122, "basement|membrane", "start", OCHRE)
tumour(134, 92)
tumour(134, 116)
tumour(150, 142)
tumour(172, 164)
arrow(158, 150, 166, 158, RED, 1.5, 6)
# vessel
rect(16, 190, 648, 44, "#f6e4df", "none", 0)
path("M16 190H176M206 190H470M500 190H664M16 234H664", RED, 3)
tumour(190, 188)
arrow(26, 212, 62, 212, RED)
text(70, 216, "blood flow", "start", RED)
tumour(246, 212)
for x, y in ((234, 204), (238, 222), (256, 222), (258, 204)):
    circle(x, y, 3, "white", BLUE, 1.5)
circle(300, 212, 9, "white", RED, 1.2)
path("M293 205l14 14m0 -14l-14 14", INK, 1.5)
for x, y in ((342, 206), (358, 214), (344, 220)):
    tumour(x, y, 8)
circle(400, 212, 9, "white", RED, 1.2)
path("M393 205l14 14m0 -14l-14 14", INK, 1.5)
tumour(462, 212)
tumour(486, 188)
tumour(500, 156)
arrow(492, 176, 497, 168, RED, 1.5, 6)
for x, y in ((590, 70), (608, 62), (626, 70), (596, 88), (614, 82), (632, 90), (606, 102), (624, 108)):
    tumour(x, y)
path("M578 60q-26 20 -14 50M642 60q16 26 0 56M590 118q22 12 44 4", RED, 2)
arrow(514, 148, 562, 112, RED, 1.5, 7)
# numbers
for x, y, n in ((58, 40, 1), (174, 120, 2), (212, 172, 3), (278, 212, 4), (456, 176, 5), (520, 166, 6), (560, 62, 7)):
    num(x, y, n)
# legend and funnel
STEPS = ["loosen contacts", "cross membrane and matrix", "enter a vessel", "survive in the blood", "stop and leave the vessel",
         "survive in the new tissue", "grow into a colony"]
for i, s in enumerate(STEPS):
    y = 290 + 28 * i
    num(26, y, i + 1)
    text(42, y + 4, s, "start")
text(250, 262, "Cells left of 10 000 in the blood (example, log scale)", "start", bold=True)
P = [1, 0.1, 0.2, 0.1, 0.05]
n = 10_000
for i, p in enumerate(P):
    n *= p
    y = 346 + 28 * i
    w = max(3, round(75 * log10(n))) if n > 1.01 else 3
    rect(250, y - 10, w, 20, SKY, BLUE, 1.5)
    t = f"{n:,.0f}".replace(",", " ")
    text(258 + w, y + 4, t + ("" if i == 0 else f"   ({100 * p:.0f} % pass)"), "start")
circle(258, 306, 3, "white", BLUE, 1.5)
text(268, 310, "platelet", "start")
circle(348, 306, 9, "white", RED, 1.2)
path("M341 299l14 14m0 -14l-14 14", INK, 1.5)
text(364, 310, "dead tumour cell", "start")
tumour(504, 306)
text(520, 310, "living tumour cell", "start")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
